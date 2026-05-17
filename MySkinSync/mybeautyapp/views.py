from pyexpat.errors import messages
from unicodedata import name
from django.conf import settings
from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse
from django.core.paginator import Paginator
import google.generativeai as genai
from django.http import JsonResponse
import json


#hashing helpers(though model has set_password and check_password methods)
from django.contrib.auth.hashers import make_password,check_password
from functools import wraps

#custom decorator for protecting views
from django.contrib import messages
from django.core.mail import send_mail,EmailMessage
import random
from .ml_engine import recommend_products,hex_to_lab

from .models import AdminActivityLog, ProductShade, SkinColorReference, User, Product,UserFeedback,Recommendation, RecommendationSession,SkinProfile

def userLogin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if request.session.get('role') != 'user':
            #add a message and redirect to login
            messages.error(request, "You must be logged in to access this page.")
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper

def adminLogin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if request.session.get('role') != 'admin':
            #add a message and redirect to login
            messages.error(request, "You must be logged in as an admin to access this page.")
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper


# Create your views here.
def index(request):
    # return HttpResponse("this is my testapp")
    return render(request,'landing/index.html')

def about(request):
    return render(request, 'landing/about.html')

def contact(request):
    if request.method == "POST":
        full_name = request.POST.get('full_name')
        sender_email = request.POST.get('email')
        message = request.POST.get('message')
        
        # Build the exact email structure you will receive
        email_subject = f"New Contact Request from {full_name}"
        email_body = f"""You have received a new contact message via SkinSync.
        
From: {full_name}
Email: {sender_email}

Message:
{message}
"""
        
        try:
            # Send email using your existing EMAIL_HOST_USER
            email = EmailMessage(
                subject=email_subject,
                body=email_body,
                from_email='settings.EMAIL_HOST_USER',
                to=['kulwinderkaurav@gmail.com'],
                reply_to=[sender_email]
            )
            email.send(fail_silently=False)
            messages.success(request, "Your message has been sent successfully! We will get back to you soon.")
        except Exception as e:
            messages.error(request, "There was a problem sending your message. Please try again later.")
            
        return redirect('contact')
        
    return render(request, 'landing/contact.html')


def sign_up(request):
    if request.method== "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        # if not username:
        #     return render(request,'landing/signup.html',{"error":"Username can not be empty"})
        if User.objects.filter(email=email).exists():
            return render(request,'landing/signup.html',{"error":"email already exists"})
        user = User(email=email,username = username,role="user")
        user.set_password(password)
        user.save()
        return redirect('login') 
    return render(request,'landing/signup.html')

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            user = None

        if user and user.check_password(password):
            # ADMIN LOGIN without otp
            if user.role == "admin":
                request.session['user_id'] = user.id
                request.session['role'] = user.role
                return redirect('admin_dashboard')
            #USER LOGIN with otp
            else:
                request.session['temp_user_id'] = user.id 
                otp = str(random.randint(100000,999999))
                request.session['temp_otp'] = otp
                send_mail(
                    'Your Login Verification Code',
                    f'Your verification code is {otp}',
                    'settings.EMAIL_HOST_USER',
                    [user.email],
                    fail_silently=False
                )
                return redirect('verify')
        else: 
            return render(request,'landing/login.html',{"error":"Invalid Credentials"})
    return render(request,'landing/login.html')

def verify_2fa(request):
    temp_id = request.session.get('temp_user_id')
    session_otp = request.session.get('temp_otp')
    if not temp_id:
        return redirect('login')
    if request.method == 'POST':
        entered_otp = request.POST.get('entered_otp')
        if entered_otp == session_otp:
            user = get_object_or_404(User,id=temp_id)
            #complete login by storing official user_id
            request.session['user_id'] = user.id
            request.session['role']= user.role
            try:
                del request.session['temp_user_id']
                del request.session['temp_otp']
            except KeyError:
                pass
            return redirect('user_dashboard')
        else:
            return render(request,'landing/verify.html',{'error':'Verification code is incorrect.'})
    return render(request,'landing/verify.html')

def logout_view(request):
    #clear session entirely
    request.session.flush()
    return redirect('login')

@userLogin_required
def user_dashboard(request):
    user = None
    uid = request.session.get('user_id')
    if uid:
        user = User.objects.filter(id=uid).first()
    return render(request,'user_dashboard/user_dashboard.html',{'user':user})


def forget_password_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, "Email not found")
            return redirect('forget_password')
        
        otp = str(random.randint(100000,999999))
        request.session['reset_otp'] = otp
        request.session['reset_email'] = user.email # Store email for later use in reset_password view
        send_mail(
            'Your Password Reset Code',
            f'Your password reset code is {otp}',
            'settings.EMAIL_HOST_USER',
            [user.email],
            fail_silently=False
        )
        messages.success(request, "OTP sent to your email") 
        return redirect('reset_password')
    return render(request,'landing/forget_password.html')

def reset_password_view(request):
    email = request.session.get('reset_email')
    session_otp = request.session.get('reset_otp')
    if not email:
        return redirect('forget_password')
    if request.method == 'POST':
        entered_otp = request.POST.get('entered_otp')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        if entered_otp == session_otp:
            if new_password != confirm_password:
                messages.error(request, "Passwords do not match")
                return redirect('reset_password')
            user = get_object_or_404(User,email=email)
            user.set_password(new_password)
            user.save()
            #clear reset session data
            try:
                del request.session['reset_otp']
                del request.session['reset_email']  
            except KeyError:
                pass
            messages.success(request, "Password reset successfully. Please log in.")
            return redirect('login')
        else:
            messages.error(request, "Invalid OTP")
            return redirect('reset_password')
    return render(request,'landing/reset_password.html')
            
@userLogin_required
def change_password(request):
    if request.method == "POST":
        uid = request.session.get('user_id')
        user = User.objects.filter(id=uid).first()

        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        # Rule A: Check if the two new passwords match each other
        if new_password != confirm_password:
            messages.error(request, "Your new passwords do not match!")
            return redirect('settings')

        # Rule B: Check if they typed their old password correctly natively
        if not user.check_password(current_password):
            messages.error(request, "Your current password was incorrect!")
            return redirect('settings')

        # Rule C: If everything is good, securely save the new password
        user.set_password(new_password)
        user.save()
        
        messages.success(request, "Password changed successfully!")
        return redirect('settings')
        
    return redirect('settings')


#User Dashboard  views 
   # feedback view
import json # Make sure this is at the top of your file if it's not already

# User Dashboard  views 
# feedback view
@userLogin_required
def feedback(request):
    user = None
    uid = request.session.get('user_id')
    if uid:
        user = User.objects.filter(id=uid).first()
        
    if request.method == "POST":
        rating = request.POST.get('rating')
        comment = request.POST.get('comment', '')

        # Validating  that a rating was given
        if rating and int(rating) > 0:
            UserFeedback.objects.create(
                user=user,
                rating=int(rating),
                comment=comment
            )
            messages.success(request, "Thank you! Your feedback has been submitted.")
            return redirect('feedback') # Refresh the page to show the success message
        else:
            messages.error(request, "Please select a star rating before submitting.")
            return redirect('feedback')
            
    # FETCH RECENT REVIEWS FOR THE TEMPLATE (This is the new part for this view)
    recent_reviews = UserFeedback.objects.all().order_by('-feedback_at')[:10]
    
    return render(request, 'user_dashboard/feedback.html', {
        'user': user,
        'recent_reviews': recent_reviews
    })

# Add this entirely new view right below the feedback view
@userLogin_required
def user_facing_feedback_summary(request):
    all_feedback = UserFeedback.objects.all().order_by('-feedback_at')[:20]     
    if not all_feedback.exists():
        return JsonResponse({'topics': [], 'problem': 'No feedback available yet.'})
        
    feedback_text = ""
    for fb in all_feedback:
        feedback_text += f"Rating: {fb.rating}/5 | Comment: {fb.comment}\n"
        
    prompt = f"""
    Analyze the following user feedback for a beauty app. 
    You must respond ONLY with a valid JSON object. Do not include markdown formatting or extra text.
    
    Required JSON format:
    {{
        "topics": [
            {{"name": "1-2 word topic", "sentiment": "positive"}},
            {{"name": "1-2 word topic", "sentiment": "negative"}},
            {{"name": "1-2 word topic", "sentiment": "positive"}}
        ],
        "problem": "A short, 20-30 word summary of the most common problem users are facing."
    }}
    
    Feedback to analyze:
    {feedback_text}
    """    
    try:
        from django.conf import settings
        genai.configure(api_key=settings.GEMINI_API_KEY)
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)        
        # Clean up the response in case Gemini wraps it in markdown code blocks
        response_text = response.text.strip().replace("```json", "").replace("```", "")
        summary_data = json.loads(response_text)
        
        return JsonResponse(summary_data)
    except Exception as e:
        return JsonResponse({'topics': [], 'problem': 'Could not generate insights at this time.'})




  # CRUD for Skin Profiles (User Dashboard)
# 1. READ: Display the User's Profile
@userLogin_required
def profile(request):
    user = None
    uid = request.session.get('user_id')
    skin_profile = None

    if uid:
        user = User.objects.filter(id=uid).first()
        # Try to fetch the user's existing skin profile
        skin_profile = SkinProfile.objects.filter(user=user).first()
        
    return render(request, 'user_dashboard/profile.html', {
        'user': user,
        'skin_profile': skin_profile
    })

# 2. CREATE: Make a New Profile
# @userLogin_required
@userLogin_required
def create_profile(request):
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first()

    if SkinProfile.objects.filter(user=user).exists():
        messages.info(request, "You already have a skin profile!")
        return redirect('profile')

    if request.method == "POST":
        skin_type = request.POST.get('skin_type')
        undertone = request.POST.get('undertone')
        
        # Grab the exact database ID from the dropdown now!
        skin_tone_id = request.POST.get('skin_tone')
        skin_color = SkinColorReference.objects.filter(id=skin_tone_id).first()
        
        is_sensitive = request.POST.get('is_sensitive') == 'yes'

        SkinProfile.objects.create(
            user=user,
            skin_type=skin_type,
            undertone=undertone,
            skin_color=skin_color,
            is_sensitive=is_sensitive 
        )
        
        messages.success(request, "Skin profile created successfully!")
        return redirect('profile')

    # Fetch all the tones to send to the HTML template
    skin_tones_qs = SkinColorReference.objects.all()
    skin_tones = list(skin_tones_qs)
    skin_tones.sort(key=lambda tone: hex_to_lab(tone.hex_code)[0], reverse=True)

    
    return render(request, 'user_dashboard/create_profile.html', {
        'user': user,
        'skin_tones': skin_tones # Pass the shades to the template!
    })


# 3. UPDATE: Edit Existing Profile
@userLogin_required
@userLogin_required
def update_profile(request):
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first()
    
    skin_profile = SkinProfile.objects.filter(user=user).first()

    if not skin_profile:
        return redirect('create_profile')

    if request.method == "POST":
        skin_profile.skin_type = request.POST.get('skin_type')
        skin_profile.undertone = request.POST.get('undertone')
        
        # Look up by ID instead of name
        skin_tone_id = request.POST.get('skin_tone')
        skin_color = SkinColorReference.objects.filter(id=skin_tone_id).first()
        skin_profile.skin_color = skin_color
        
        skin_profile.is_sensitive = request.POST.get('is_sensitive') == 'yes'  
        
        skin_profile.save() 
        
        messages.success(request, "Skin profile updated successfully!")
        return redirect('profile')

    # Fetch all the tones to send to the HTML template
    skin_tones_qs = SkinColorReference.objects.all()
    skin_tones = list(skin_tones_qs)
    skin_tones.sort(key=lambda tone: hex_to_lab(tone.hex_code)[0], reverse=True)


    return render(request, 'user_dashboard/update_profile.html', {
        'user': user,
        'skin_profile': skin_profile, 
        'skin_tones': skin_tones # Pass the shades to the template!
    })

# 4. DELETE / RESET: Clear Profile 
@userLogin_required
def delete_profile(request):
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first()
    
    # Delete if it exists
    SkinProfile.objects.filter(user=user).delete()
    
    messages.success(request, "Your skin profile has been reset to defaults.")
    return redirect('profile')


 #TEMPORARY PROFILE OVERRIDE
@userLogin_required
def set_override(request):
    if request.method == "POST":
        request.session['temp_skin_type'] = request.POST.get('skin_type')
        request.session['temp_undertone'] = request.POST.get('undertone')
        request.session['temp_skin_color_id'] = request.POST.get('skin_tone')
        request.session['temp_is_sensitive'] = request.POST.get('is_sensitive') == 'yes'
        
        # 2. Redirect them to the results matching engine
        messages.success(request, "Temporary Override Applied!")
        return redirect('results') # Assuming 'results' is where they see the products
        
    return redirect('recommendations')

@userLogin_required
def clear_override(request):
    if request.method == "POST":
        # Delete keys from the session if they exist
        keys_to_delete = ['temp_skin_type', 'temp_undertone', 'temp_skin_color_id', 'temp_is_sensitive']
        
        for key in keys_to_delete:
            if key in request.session:
                del request.session[key]
                
        messages.info(request, "Temporary override cleared. Using your saved profile.")
    
    return redirect('recommendations')

   # recommendations view
@userLogin_required
def recommendations(request):
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first()
    
    # 1. Fetch all the tones from the database
    skin_tones_qs = SkinColorReference.objects.all()
    skin_tones = list(skin_tones_qs)
    skin_tones.sort(key=lambda tone: hex_to_lab(tone.hex_code)[0], reverse=True)

    
    # 2. Check if an override is active so the HTML knows!
    has_override = 'temp_skin_type' in request.session
    
    return render(request, 'user_dashboard/recommendations.html', {
        'user': user,
        'skin_tones': skin_tones, 
        'has_override': has_override
    })

@userLogin_required
def recent_recommendations(request):
    """
    Retrieves the logged-in user's historic recommendations,
    sorts them by time (newest first), and paginates them.
    """
    user = None
    uid = request.session.get('user_id')
    if uid:
        user = User.objects.filter(id=uid).first()
        
    # Fetch recommendations belonging to the user's sessions, sort newest first
    # Using select_related to optimize database queries for related models
    history_queryset = Recommendation.objects.filter(
        session__user=user
    ).select_related(
        'product', 'shade', 'session'
    ).order_by('-session__generated_at')

    # Pagination: 10 items per page
    paginator = Paginator(history_queryset, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'user_dashboard/recent_recommendations.html', {
        'user': user,
        'page_obj': page_obj
    })

@userLogin_required
def results(request):
    user = None
    uid = request.session.get('user_id')
    if uid:
        user = User.objects.filter(id=uid).first()
        
    active_profile = None

    if request.method == "POST":
        mode = request.POST.get('mode')
        category = request.POST.get('category', 'foundation').lower()
        concealer_goal = request.POST.get('concealer_goal', 'spot')
        min_price = request.POST.get('min_price', 0)
        max_price = request.POST.get('max_price', 100000)

        # 1. OVERRIDE MODE: Build a temporary, unsaved SkinProfile
        if mode == 'override':
            request.session['temp_skin_type'] = request.POST.get('skin_type')
            request.session['temp_undertone'] = request.POST.get('undertone')
            request.session['temp_skin_color_id'] = request.POST.get('skin_tone')
            request.session['temp_is_sensitive'] = request.POST.get('is_sensitive') == 'yes'
            
            skin_tone_id = request.session.get('temp_skin_color_id')
            skin_color = SkinColorReference.objects.filter(id=skin_tone_id).first()
            
            # This is sent to the ML engine without saving to the DB
            active_profile = SkinProfile(
                skin_color=skin_color,
                skin_type=request.session.get('temp_skin_type'),
                undertone=request.session.get('temp_undertone'),
                is_sensitive=request.session.get('temp_is_sensitive')
            )

        # 2. SAVED MODE: Fetch their actual DB profile
        elif mode == 'saved':
            keys_to_delete = ['temp_skin_type', 'temp_undertone', 'temp_skin_color_id', 'temp_is_sensitive']
            for key in keys_to_delete:
                if key in request.session:
                    del request.session[key]
                    
            active_profile = SkinProfile.objects.filter(user=user).first()

    # Fallback if they visit via GET request
    if not active_profile:
        if request.session.get('temp_skin_color_id'):
            skin_tone_id = request.session.get('temp_skin_color_id')
            skin_color = SkinColorReference.objects.filter(id=skin_tone_id).first()
            active_profile = SkinProfile(
                skin_color=skin_color,
                skin_type=request.session.get('temp_skin_type'),
                undertone=request.session.get('temp_undertone'),
                is_sensitive=request.session.get('temp_is_sensitive')
            )
        else:
            active_profile = SkinProfile.objects.filter(user=user).first()
            
    # ------ RUN THE ML ENGINE ------
    ml_results = []
    if active_profile and active_profile.skin_color:
        
        # This calls your amazing code!
        ml_results = recommend_products(
            active_profile, 
            category=category, 
            concealer_goal=concealer_goal, 
            min_price=min_price, 
            max_price=max_price, 
            top_n=6
        )

        
        # Save historical session data
        session = RecommendationSession.objects.create(
            user=user,
            profile=active_profile if active_profile.id else None # Only save if it's the real DB profile
        )
        
        for rec in ml_results:
            Recommendation.objects.create(
                session=session,
                product=rec['product'],
                shade=rec['shade'],
                match_score=rec['match_score']    
            )

    return render(request, 'user_dashboard/results.html', {
        'user': user,
        'recommendations': ml_results
    })


#SETTINGS VIEW
@userLogin_required
def settings(request):
    user = None
    uid = request.session.get('user_id')
    if uid:
        user = User.objects.filter(id=uid).first()
    return render(request,'user_dashboard/settings.html',{'user': user})

    #Updating user account details(username and email)
@userLogin_required
def update_user_account(request):
    # 1. Get the currently logged in user
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first()
    
    # 2. If form is submitted via POST
    if request.method == "POST":
        new_username = request.POST.get('username')
        new_email = request.POST.get('email')
        
        # Security Check: Ensure the new email isn't already used by someone else
        if new_email != user.email and User.objects.filter(email=new_email).exists():
            messages.error(request, "This email is already in use by another account.")
        else:
            # 3. Update the database
            user.username = new_username
            user.email = new_email
            user.save()
            
            messages.success(request, "Account updated successfully!")
            return redirect('settings') # Send them back to their settings page
    return render(request, 'user_dashboard/update_user_account.html', {'user': user})

    

# ADMIN DASHBOARD VIEWS
@adminLogin_required
def admin_dashboard(request):

    user = None
    uid = request.session.get('user_id')
    if uid:
        user = User.objects.filter(id=uid).first()
        
    # --- GET TOTAL COUNTS ---
    # Counting users where role is 'user' (excluding admins)
    total_users = User.objects.filter(role='user').count()
    total_products = Product.objects.count()
    total_shades = ProductShade.objects.count()
    total_recommendations = Recommendation.objects.count()
    total_feedback = UserFeedback.objects.count()
    
    # Fetch the 5 most recent recommendation sessions
    recent_sessions = RecommendationSession.objects.all().order_by('-generated_at')[:8]
    
    # Fetch the 5 most recent admin activity logs
    recent_activity = AdminActivityLog.objects.all().order_by('-action_time')[:5]
    
    # passing everything to template
    context = {
        'user': user,
        'total_users': total_users,
        'total_products': total_products,
        'total_shades': total_shades,
        'total_recommendations': total_recommendations,
        'total_feedback': total_feedback,
        'recent_sessions': recent_sessions,
        'recent_activity': recent_activity,
    }

    return render(request, 'admin_dashboard/admin_dashboard.html', context)

#settings views for admin

 # USER MANAGEMENT VIEWS
        # 1. Read: View all users (List with optional basic search filter)
@adminLogin_required
def users(request):
    uid = request.session.get('user_id')
    user = None
    if uid:
        user = User.objects.filter(id=uid).first()
        
    search_query = request.GET.get('search', '')
    if search_query:
        # Filter by username or email
        all_users = User.objects.filter(username__icontains=search_query) | User.objects.filter(email__icontains=search_query)
    else:
        all_users = User.objects.all().order_by('-created_at')

    return render(request, 'admin_dashboard/users.html', {
        'user': user, # The currently logged-in admin (for the sidebar/header)
        'all_users': all_users,
        'search_query': search_query
    })

        # 2. Read: View individual user details and their Skin Profile
@adminLogin_required
def view_user(request, id):
    uid = request.session.get('user_id')
    admin_user = None
    if uid:
        admin_user = User.objects.filter(id=uid).first()
        
    target_user = get_object_or_404(User, id=id)
    
    # Get the user's skin profile using the related_name defined in models.py
    skin_profile = target_user.skin_profiles.first()

    # UPDATED to point to view_user_profile.html
    return render(request, 'admin_dashboard/view_user_profile.html', {
        'user': admin_user,          # The currently logged-in admin
        'target_user': target_user,  # The user whose profile is being viewed
        'skin_profile': skin_profile # Their associated skin profile
    })

        # 3. Update: Edit user role & reset password
@adminLogin_required
def update_user(request, id):
    uid= request.session.get('user_id')
    admin_user = User.objects.filter(id=uid).first() if uid else None
    target_user = get_object_or_404(User, id=id)
    
    if request.method == "POST":
        role = request.POST.get("role")
        new_password = request.POST.get("password")
        
        updated = False
        if role:
            target_user.role = role
            updated = True
            
        if new_password:
            target_user.set_password(new_password)
            updated = True
            
        if updated:
            target_user.save()
            AdminActivityLog.objects.create(
                admin=admin_user,
                action="Updated User",
                target_entity=target_user.username
            )
            messages.success(request, f"User {target_user.username} updated successfully!")
            
        return redirect('users')

    
    
    return render(request, 'admin_dashboard/update_user.html', {
        'user': admin_user,         # The currently logged-in admin
        'target_user': target_user  # The user being edited
    })

    # 4. Delete: Remove a user account
@adminLogin_required
def delete_user(request, id):
    uid = request.session.get('user_id')
    user= User.objects.filter(id=uid).first() if uid else None
    target_user = get_object_or_404(User, id=id)
    
    # Prevent the admin from deleting their own account via this endpoint
    if target_user.id == request.session.get('user_id'):
        messages.error(request, "You cannot delete your currently active admin account.")
        return redirect('users')
    AdminActivityLog.objects.create(
        admin=user,
        action="Deleted User",
        target_entity=target_user.username
        )
    target_user.delete()
    messages.success(request, "User deleted successfully!")
    return redirect('users')


#  PRODUCTS CRUD

# 1. Read: View all products with search & filter
@adminLogin_required
def products(request):
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first() if uid else None
    
    all_products = Product.objects.all().order_by('-id')
    
    search_query = request.GET.get('search', '')
    if search_query:
        all_products = all_products.filter(name__icontains=search_query) | all_products.filter(brand__icontains=search_query)
        
    category_filter = request.GET.get('category', '')
    if category_filter:
        all_products = all_products.filter(category=category_filter)

    return render(request, 'admin_dashboard/products.html', {
        'user': user,
        'all_products': all_products, # <-- THIS LINE is what sends the DB items to HTML!
        'search_query': search_query,
        'category_filter': category_filter
    })


# 2. Create: Add a new product (Defaults to Active)
@adminLogin_required
def add_product(request):
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first() if uid else None
    if request.method == "POST":
        name = request.POST.get("name")
        brand = request.POST.get("brand")
        category = request.POST.get("category")
        price = request.POST.get("price")
        image_url = request.POST.get("image_url")
        ingredients = request.POST.get("ingredients")
        finish = request.POST.get("finish") 
        affiliate_link = request.POST.get("affiliate_link")
        # Product creates with default `is_active=True` as defined in your models.py
        Product.objects.create(
            name=name,
            brand=brand,
            category=category,
            price=price,
            image_url=image_url if image_url else None,
            ingredients=ingredients if ingredients else None,
            finish=finish if finish else None,
            affiliate_link=affiliate_link if affiliate_link else None
            
        )
        AdminActivityLog.objects.create(
            admin=user, 
            action='Added Product',
            target_entity=name 
        )
        messages.success(request, f"Product '{name}' added successfully!")
        return redirect('products')
    
    return render(request, 'admin_dashboard/add_product.html')

# 3. Update: Edit existing product details (Status/Toggle removed from here)
@adminLogin_required
def update_product(request, id):
    product = get_object_or_404(Product, id=id)
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first() if uid else None
    if request.method == "POST":
        product.name = request.POST.get("name")
        product.brand = request.POST.get("brand")
        product.category = request.POST.get("category")
        product.price = request.POST.get("price")
        product.image_url = request.POST.get("image_url")
        product.ingredients = request.POST.get("ingredients")
        product.finish = request.POST.get("finish")
        product.affiliate_link = request.POST.get("affiliate_link")
        
        product.save()
        AdminActivityLog.objects.create(
            admin=user, 
            action='Updated Product',
            target_entity=product.name 
        )
        messages.success(request, f"Product '{product.name}' updated successfully!")
        return redirect('products')
        
    
    return render(request, 'admin_dashboard/update_product.html', {
        'user': user,
        'product': product
    })

# 4. Delete: Remove a product
@adminLogin_required
def delete_product(request, id):
    uid = request.session.get('user_id')
    user= User.objects.filter(id=uid).first() if uid else None
    product = get_object_or_404(Product, id=id)
    product_name = product.name
    
    product.delete() 
    AdminActivityLog.objects.create(
        admin=user, 
        action='Deleted Product',
        target_entity=product_name 
        )
    messages.success(request, f"Product '{product_name}' deleted successfully!")
    return redirect('products')

# 5. Quick Toggle: Activate or Deactivate a product directly from the table
@adminLogin_required
def toggle_product_status(request, id):
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first() if uid else None
    product = get_object_or_404(Product, id=id)
    
    # Toggle the boolean value
    product.is_active = not product.is_active
    product.save()
    
    status_text = "activated" if product.is_active else "deactivated"
    # admin_user = User.objects.filter(id=uid).first() if uid else None
    AdminActivityLog.objects.create(
        admin=user,
        action=f"{status_text.title()} Product",   # e.g. “Activated Product” or “Deactivated Product”
        target_entity=product.name
    )
    messages.success(request, f"Product '{product.name}' has been {status_text}.")
    
    return redirect('products')
 

# PRODUCT SHADES CRUD


# 1. Read: View all shades with search & filter
@adminLogin_required
def shades(request):
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first() if uid else None
    
    # We use select_related('product') to efficiently fetch the linked Product data 
    all_shades = ProductShade.objects.select_related('product').all().order_by('-id')
    
    # Powerful search: search by exact shade name, OR search by the parent product's name!
    search_query = request.GET.get('search', '')
    if search_query:
        all_shades = all_shades.filter(shade_name__icontains=search_query) | all_shades.filter(product__name__icontains=search_query)
        
    undertone_filter = request.GET.get('undertone', '')
    if undertone_filter:
        all_shades = all_shades.filter(suitable_undertone=undertone_filter)

    return render(request, 'admin_dashboard/shades.html', {
        'user': user,
        'all_shades': all_shades,
        'search_query': search_query,
        'undertone_filter': undertone_filter
    })

# 2. Create: Add a new shade
@adminLogin_required
def add_shade(request):
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first() if uid else None
    if request.method == "POST":
        product_id = request.POST.get("product_id")
        shade_name = request.POST.get("shade_name")
        shade_hex_code = request.POST.get("shade_hex_code")
        suitable_undertone = request.POST.get("suitable_undertone")
        # Checkboxes send 'on' if checked, otherwise nothing
        suitable_for_sensitive = request.POST.get("suitable_for_sensitive") == 'on'
        
        # Get the actual parent Product object from the database using the ForeignKey ID
        parent_product = get_object_or_404(Product, id=product_id)
        
        ProductShade.objects.create(
            product=parent_product,
            shade_name=shade_name,
            shade_hex_code=shade_hex_code,
            suitable_undertone=suitable_undertone,
            suitable_for_sensitive=suitable_for_sensitive
        )
        AdminActivityLog.objects.create(
        admin=user,
        action="Added Shade",
        target_entity=shade_name
        )
        messages.success(request, f"Shade '{shade_name}' added successfully to {parent_product.name}!")
        return redirect('shades')
    
    
    # We must pass all active products to the template so the admin can pick one from a Dropdown!
    all_products = Product.objects.filter(is_active=True).order_by('name') 
    
    return render(request, 'admin_dashboard/add_product_shade.html', {
        'user': user,
        'all_products': all_products
    })

# 3. Update: Edit existing shade details
@adminLogin_required
def update_shade(request, id):
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first() if uid else None
    shade = get_object_or_404(ProductShade, id=id)
    
    if request.method == "POST":
        product_id = request.POST.get("product_id")
        
        # Re-link the shade to the newly selected product
        shade.product = get_object_or_404(Product, id=product_id)
        shade.shade_name = request.POST.get("shade_name")
        shade.shade_hex_code = request.POST.get("shade_hex_code")
        shade.suitable_undertone = request.POST.get("suitable_undertone")
        shade.suitable_for_sensitive = request.POST.get("suitable_for_sensitive") == 'on'
        
        shade.save()
        AdminActivityLog.objects.create(
        admin=user,
        action="Updated Shade",
        target_entity=shade.shade_name
        )
        messages.success(request, f"Shade '{shade.shade_name}' updated successfully!")
        return redirect('shades')
    
    all_products = Product.objects.filter(is_active=True).order_by('name')
    
    return render(request, 'admin_dashboard/update_product_shade.html', {
        'user': user,
        'shade': shade,
        'all_products': all_products
    })

# 4. Delete: Remove a shade
@adminLogin_required
def delete_shade(request, id):
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first() if uid else None
    shade = get_object_or_404(ProductShade, id=id)
    shade_name = shade.shade_name
    
    shade.delete() 
    AdminActivityLog.objects.create(
        admin=user,
        action="Deleted Shade",
        target_entity=shade_name
        )
    messages.success(request, f"Shade '{shade_name}' deleted successfully!")
    return redirect('shades')

#SKIN TONES CRUD
    #skin tones view from admin
@adminLogin_required
def skin_tones(request):
    uid = request.session.get('user_id')
    user = None
    if uid:
        user = User.objects.filter(id=uid).first()
        skin_tones = SkinColorReference.objects.all()

    return render(request,'admin_dashboard/skin_tones.html',{
        'user': user,
        'skin_tones': skin_tones
    })

    #create skin tone
@adminLogin_required
def create_skin_tone(request):
    uid = request.session.get('user_id')
    user= User.objects.filter(id=uid).first() if uid else None
    if request.method == "POST":

        name = request.POST.get("skin_color_name")
        hex_code = request.POST.get("hex_code")
        

        SkinColorReference.objects.create(
            skin_color_name=name,
            hex_code=hex_code,
            )
        messages.success(request, "Skin tone added successfully!")
        AdminActivityLog.objects.create(
        admin=user,
        action="Added Skin Tone",
        target_entity=name
        )
        return redirect('skin_tones')
    return render(request,'admin_dashboard/add_skin_tone.html')

    # delete skin tone
@adminLogin_required
def delete_skin_tone(request, id):
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first() if uid else None
    tone = SkinColorReference.objects.get(id=id)
    tone.delete()
    AdminActivityLog.objects.create(
        admin=user,
        action="Deleted Skin Tone",
        target_entity=tone.skin_color_name
        )
    messages.success(request, "Skin tone deleted successfully!")
    return redirect("skin_tones")

    # update skin tone
@adminLogin_required
def update_skin_tone(request, id):
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first() if uid else None

    tone = SkinColorReference.objects.get(id=id)

    if request.method == "POST":
        tone.skin_color_name = request.POST.get("skin_color_name")
        tone.hex_code = request.POST.get("hex_code")
       

        tone.save()
        AdminActivityLog.objects.create(
        admin=user,
        action="Updated Skin Tone",
        target_entity=tone.skin_color_name
        )
        messages.success(request, "Skin tone updated successfully!")
        return redirect("skin_tones")


    return render(request,'admin_dashboard/update_skin_tone.html', {'tone': tone})

    # recommendations view from admin
@adminLogin_required
def admin_recommendations(request):
    user = None
    uid = request.session.get('user_id')
    if uid:
        user = User.objects.filter(id=uid).first()
        
    # Fetch all recommendation sessions ordered by newest first
    # prefetch_related is used to efficiently load the linked recommendations to prevent N+1 queries
    all_sessions = RecommendationSession.objects.prefetch_related('recommendations').all().order_by('-generated_at')
    
    return render(request,'admin_dashboard/admin_recommendations.html', {
        'user': user,
        'all_sessions': all_sessions
    }) 

    # feedback view from admin
@adminLogin_required
def admin_feedback(request):

    user = None
    uid = request.session.get('user_id')
    if uid:
        user = User.objects.filter(id=uid).first()
        
    # Get all feedback, sorted by newest first
    feedback_qs = UserFeedback.objects.all().order_by('-feedback_at')
    
    # Calculate statistics based on ratings
    total_feedbacks = feedback_qs.count()
    positive_feedbacks_count = feedback_qs.filter(rating__gte=4).count() # 4 and 5 stars
    negative_feedbacks_count = feedback_qs.filter(rating__lte=3).count() # 1 to 3 stars
    
    # Calculate satisfaction rate percentage
    if total_feedbacks > 0:
        satisfaction_rate = (positive_feedbacks_count / total_feedbacks) * 100
    else:
        satisfaction_rate = 0.0
        
    context = {
        'user': user,
        'feedbacks': feedback_qs,
        'positive_feedbacks_count': positive_feedbacks_count,
        'negative_feedbacks_count': negative_feedbacks_count,
        'satisfaction_rate': round(satisfaction_rate, 1), # Round to 1 decimal place
    }

    return render(request, 'admin_dashboard/admin_feedback.html', context)

    # AI Feedback Summarization View
@adminLogin_required
def generate_feedback_summary(request):
    from django.conf import settings

    # 1. Get all feedback from the database
    all_feedback = UserFeedback.objects.all().order_by('-feedback_at')

    # 2. If there's no feedback, return early
    if not all_feedback.exists():
        return JsonResponse({'summary': 'No feedback available to analyze yet. Users need to submit feedback first.'})

    # 3. Format each feedback into a readable string for the AI
    feedback_text = ""
    for fb in all_feedback:
        comment = fb.comment if fb.comment else "No comment provided"
        feedback_text += f"Rating: {fb.rating}/5 | Comment: {comment}\n"

    # 4. Build the AI prompt
    prompt = """You are an expert product analyst for a beauty recommendation app called SkinSync.
I will provide you with user feedback comments, each with a star rating (1-5) and a text comment.
Do not include any conversational introductory or concluding sentences. Start your response immediately with the first heading.

Analyze ALL the feedback and produce a structured report with these sections:
1. EXECUTIVE SUMMARY: A concise 2-3 sentence overview of overall user sentiment.
2. OVERALL SENTIMENT: State if it is Highly Positive, Mostly Positive, Mixed, Mostly Negative, or Highly Negative. Explain briefly why.
3. KEY THEMES: Identify the top 3-5 recurring topics users mention (e.g., shade accuracy, app performance, product variety, pricing). For each theme, note how many comments relate to it.
4. ACTIONABLE INSIGHTS: A prioritized bullet list of improvements the development team should consider, ordered by impact.
5. URGENT RED FLAGS: Any critical bugs, safety concerns, or severe complaints that need immediate attention. If none exist, state "No urgent issues detected."

Here is the user feedback:

""" + feedback_text

    # 5. Call the Gemini API
    try:
        genai.configure(api_key=settings.GEMINI_API_KEY)
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)
        summary = response.text
    except Exception as e:
        summary = f"Error generating summary: {str(e)}"

    # 6. Return the AI's response as JSON
    return JsonResponse({'summary': summary})

    # activity logs view from admin
@adminLogin_required
def activity(request):
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first() if uid else None
    
    # Get all logs, newest first
    all_logs = AdminActivityLog.objects.all().order_by('-action_time')
    
    return render(request, 'admin_dashboard/activity.html', {
        'user': user,
        'all_logs': all_logs
    })

    # admin settings view

# admin settings view
@adminLogin_required
def admin_settings(request):
    # Just loads the page
    uid = request.session.get('user_id')
    user = User.objects.filter(id=uid).first() if uid else None
    return render(request, 'admin_dashboard/admin_settings.html', {'user': user})
@adminLogin_required
def admin_change_email(request):
    if request.method == "POST":
        uid = request.session.get('user_id')
        user = User.objects.filter(id=uid).first() if uid else None
        new_email = request.POST.get('email')
        
        if new_email == user.email:
            messages.info(request, "This is already your current email address.")
            return redirect('admin_settings')
            
        if User.objects.filter(email=new_email).exists():
            messages.error(request, "This email is already in use by another account.")
            return redirect('admin_settings')
            
        otp = str(random.randint(100000, 999999))
        request.session['admin_reset_otp'] = otp
        request.session['admin_reset_email'] = new_email
        
        # Notice the quotes around 'settings.EMAIL_HOST_USER' just like your forget_password view
        send_mail(
            'Your verification Code for Email Change',
            f'Your verification code is {otp}',
            'settings.EMAIL_HOST_USER',  
            [user.email],          
            fail_silently=False
        )
        messages.success(request, "OTP sent to your current email.")
        return redirect('admin_verify_otp') # Redirects to the OTP page
        
    return redirect('admin_settings')
@adminLogin_required
def admin_verify_otp(request):
    # Support cancelling the flow
    if request.method == "GET" and request.GET.get('cancel') == 'true':
        try:
            del request.session['admin_reset_otp']
            del request.session['admin_reset_email']
        except KeyError:
            pass
        messages.info(request, "Email change cancelled.")
        return redirect('admin_settings')
    pending_email = request.session.get('admin_reset_email')
    session_otp = request.session.get('admin_reset_otp')
    if not pending_email:
        return redirect('admin_settings')
    if request.method == "POST":
        entered_otp = request.POST.get('otp')
        
        if entered_otp == session_otp:
            uid = request.session.get('user_id')
            user = User.objects.filter(id=uid).first()
            user.email = pending_email
            user.save()
            
            try:
                del request.session['admin_reset_otp']
                del request.session['admin_reset_email']
            except KeyError:
                pass
                
            messages.success(request, "Email successfully updated!")
            return redirect('admin_settings')
        else:
            messages.error(request, "Invalid OTP")
            return redirect('admin_verify_otp')
            
    # GET method loads the new template
    return render(request, 'admin_dashboard/admin_otp_verify.html')
@adminLogin_required
def admin_change_password(request):
    # Your exact logic from the change_password screenshot
    if request.method == "POST":
        uid = request.session.get('user_id')
        user = User.objects.filter(id=uid).first()
        
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        if new_password != confirm_password:
            messages.error(request, "Your new passwords do not match!")
            return redirect('admin_settings')
            
        if not user.check_password(current_password):
            messages.error(request, "Your current password was incorrect!")
            return redirect('admin_settings')
            
        user.set_password(new_password)
        user.save()
        messages.success(request, "Password changed successfully!")
        return redirect('admin_settings')
        
    return redirect('admin_settings')
