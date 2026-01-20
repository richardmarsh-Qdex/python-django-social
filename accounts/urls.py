from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', views.login, name='login'),
    path('profile/', views.profile, name='profile'),
    path('follow/<int:user_id>/', views.follow_user, name='follow'),
]
