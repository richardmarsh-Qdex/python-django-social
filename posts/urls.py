from django.urls import path
from . import views

urlpatterns = [
    path('', views.PostListCreateView.as_view(), name='post-list-create'),
    path('<int:pk>/', views.PostDetailView.as_view(), name='post-detail'),
    path('user/<int:user_id>/', views.user_posts, name='user-posts'),
    path('feed/', views.feed, name='feed'),
]
