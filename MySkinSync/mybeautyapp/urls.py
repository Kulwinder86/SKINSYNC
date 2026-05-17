"""
URL configuration for MySkinSync project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
   path('', views.index, name='index'),
   path('about/', views.about, name='about'),
   path('contact/', views.contact, name='contact'),
   path('signup/', views.sign_up, name='signup'),
   path('login/', views.login_view, name='login'),
   path('verify/', views.verify_2fa, name='verify'),
   path('logout/', views.logout_view, name='logout'),
   path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
   path('user_dashboard/', views.user_dashboard, name='user_dashboard'),
   path('forget_password/', views.forget_password_view, name='forget_password'),
   path('reset_password/', views.reset_password_view, name='reset_password'),
   # user dashboard urls
    # profile urls
       # user dashboard urls - Skin Profile CRUD
   path('user_dashboard/profile/', views.profile, name='profile'),
   path('user_dashboard/profile/create/', views.create_profile, name='create_profile'),
   path('user_dashboard/profile/update/', views.update_profile, name='update_profile'),
   path('user_dashboard/profile/reset/', views.delete_profile, name='delete_profile'),

   path('user_dashboard/recommendations/', views.recommendations, name='recommendations'),
   path('user_dashboard/results/', views.results, name='results'),
   path('user_dashboard/history/', views.recent_recommendations, name='recent_recommendations'),

     #settings urls 
   path('user_dashboard/settings/', views.settings, name='settings'),
   path('user_dashboard/settings/update/', views.update_user_account, name='update_user_account'),
   path('user_dashboard/change-password/', views.change_password, name='change_password'),
    #temporary feedback url
      # Add these below your other user_dashboard urls
   path('search/override/', views.set_override, name='set_override'),
   path('search/override/clear/', views.clear_override, name='clear_override'),
 

   path('user_dashboard/feedback/', views.feedback, name='feedback'),
   path('user_dashboard/feedback/summary/', views.user_facing_feedback_summary, name='user_facing_feedback_summary'),



    # admin dashboard urls
        # user management urls
   path('admin_dashboard/users/', views.users, name='users'),
   path('admin_dashboard/users/<int:id>/', views.view_user, name='view_user'),
   path('admin_dashboard/users/<int:id>/update/', views.update_user, name='update_user'),
   path('admin_dashboard/users/<int:id>/delete/', views.delete_user, name='delete_user'),
        #product management urls
    path('admin_dashboard/products/', views.products, name='products'),
    path('admin_dashboard/products/add/', views.add_product, name='add_product'),
    path('admin_dashboard/products/<int:id>/update/', views.update_product, name='update_product'),
    path('admin_dashboard/products/<int:id>/delete/', views.delete_product, name='delete_product'),
    path('admin_dashboard/products/<int:id>/toggle-status/', views.toggle_product_status, name='toggle_product_status'),


        #product shade management urls
       # Product Shades URLs
   path('admin_dashboard/shades/', views.shades, name='shades'),
   path('admin_dashboard/shades/add/', views.add_shade, name='add_shade'),
   path('admin_dashboard/shades/<int:id>/update/', views.update_shade, name='update_shade'),
   path('admin_dashboard/shades/<int:id>/delete/', views.delete_shade, name='delete_shade'),


   #skin tones urls
    path('admin_dashboard/skin_tones/', views.skin_tones, name='skin_tones'),
    path('skin-tones/create/', views.create_skin_tone, name='create_skin_tone'),
    path('skin-tones/update/<int:id>/', views.update_skin_tone, name='update_skin_tone'),
    path('skin-tones/delete/<int:id>/', views.delete_skin_tone, name='delete_skin_tone'),

   path('admin_dashboard/admin_recommendations/', views.admin_recommendations, name='admin_recommendations'),
   path('admin_dashboard/admin_feedback/', views.admin_feedback, name='admin_feedback'),
   path('admin_dashboard/admin_feedback/generate-summary/', views.generate_feedback_summary, name='generate_feedback_summary'),

   path('admin_dashboard/activity/', views.activity, name='activity'),
   # admin settings urls 
   path('admin_dashboard/admin_settings/', views.admin_settings, name='admin_settings'),
   path('admin_dashboard/admin_change_email/', views.admin_change_email, name='admin_change_email'),
   path('admin_dashboard/admin_verify_otp/', views.admin_verify_otp, name='admin_verify_otp'),
   path('admin_dashboard/admin_change_password/', views.admin_change_password, name='admin_change_password'),



]
