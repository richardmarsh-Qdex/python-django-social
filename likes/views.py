from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Like
from posts.models import Post

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def toggle_like(request, post_id):
    try:
        post = Post.objects.get(id=post_id)
    except Post.DoesNotExist:
        return Response({"error": "Post not found"}, status=status.HTTP_404_NOT_FOUND)

    like, created = Like.objects.get_or_create(post=post, user=request.user)
    
    if not created:
        like.delete()
        return Response({"message": "Like removed", "liked": False})
    
    return Response({"message": "Post liked", "liked": True})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def check_like(request, post_id):
    is_liked = Like.objects.filter(post_id=post_id, user=request.user).exists()
    return Response({"liked": is_liked})
