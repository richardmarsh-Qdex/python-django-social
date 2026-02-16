from django.urls import path
from . import views

urlpatterns = [
    path('post/<int:post_id>/', views.toggle_like, name='toggle-like'),
    path('post/<int:post_id>/check/', views.check_like, name='check-like'),
]
