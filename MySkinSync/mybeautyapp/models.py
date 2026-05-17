from django.db import models

# Create your models here.

# 1. Users (Completely Manual)
class User(models.Model):
    # 'id' is automatically created by Django
    username = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255) # You will need to manually hash this in your views!
    role = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    def set_password(self, raw_password):
        from django.contrib.auth.hashers import make_password
        self.password = make_password(raw_password)

    def check_password(self,raw_password):
        from django.contrib.auth.hashers import check_password
        return check_password(raw_password, self.password)

    def __str__(self):
        return self.username

# 2. Skin Color Reference
class SkinColorReference(models.Model):
    # 'id' is automatically created by Django
    skin_color_name = models.CharField(max_length=100)
    hex_code = models.CharField(max_length=7)
    # skin_family = models.CharField(max_length=100)
  

    def __str__(self):
        return self.skin_color_name

# 3. Products
class Product(models.Model):
    # id' is automatically created by Django
    name = models.CharField(max_length=255)
    brand = models.CharField(max_length=255)
    category = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image_url = models.URLField(max_length=500, blank=True, null=True)
    ingredients = models.TextField(blank=True, null=True)
    finish = models.CharField(max_length=100, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    affiliate_link = models.URLField(max_length=1000, blank=True, null=True, help_text="Link to Amazon/Nykaa")
    def __str__(self):
        return f"{self.brand} - {self.name}"

# 7. Skin Profiles
class SkinProfile(models.Model):
    # 'id' is automatically created
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='skin_profiles')
    skin_color = models.ForeignKey(SkinColorReference, on_delete=models.SET_NULL, null=True)
    skin_type = models.CharField(max_length=100)
    undertone = models.CharField(max_length=100)
    is_sensitive = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} profile"

# 4. Recommendation Sessions
class RecommendationSession(models.Model):
    # 'id' is automatically created
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recommendation_sessions')
    profile = models.ForeignKey(SkinProfile, on_delete=models.SET_NULL, null=True)
    generated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Session {self.id} - {self.user.username}"


# 6. Admin Activity Log
class AdminActivityLog(models.Model):
    # 'id' is automatically created
    admin = models.ForeignKey(User, on_delete=models.CASCADE, related_name='admin_logs')
    action = models.CharField(max_length=255)
    target_entity = models.CharField(max_length=100)
    action_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.admin.username} - {self.action}"

# 8. Product Shades
class ProductShade(models.Model):
    # 'id' is automatically created
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='shades')
    shade_name = models.CharField(max_length=100)
    shade_hex_code = models.CharField(max_length=7)
    suitable_undertone = models.CharField(max_length=100)
    suitable_for_sensitive = models.BooleanField(default=False)

    def __str__(self):
        return self.shade_name

# 10. Recommendations
class Recommendation(models.Model):
    # 'id' is automatically created
    session = models.ForeignKey(RecommendationSession, on_delete=models.CASCADE, related_name='recommendations')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    shade = models.ForeignKey(ProductShade, on_delete=models.SET_NULL, null=True)
    match_score = models.FloatField()


    def __str__(self):
      return f"{self.product.name} recommendation"
    
# 9. User Feedback
class UserFeedback(models.Model):
    # 'id' is automatically created
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='feedbacks')
    # recommendation = models.ForeignKey(Recommendation, on_delete=models.CASCADE, related_name='feedbacks')
    # liked = models.BooleanField()
    rating = models.IntegerField(default=5)  # 1-5 scale
    comment = models.TextField(blank=True, null=True)
    feedback_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Feedback by {self.user.username}"