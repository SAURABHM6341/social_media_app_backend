from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import Post
from .serializers import PostSerializer, PostDetailSerializer
from .permissions import IsOwnerOrReadOnly
from comment.models import Comment
from comment.serializers import CommentSerializer


class PostViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Post CRUD operations with filtering, search, and ordering
    """
    queryset = Post.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['owner']
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'updated_at']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        """Use detailed serializer for retrieve action"""
        if self.action == 'retrieve':
            return PostDetailSerializer
        return PostSerializer
    
    def perform_create(self, serializer):
        """Set the owner to the current user when creating a post"""
        serializer.save(owner=self.request.user)
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def like(self, request, pk=None):
        """
        Toggle like/unlike for a post
        Endpoint: POST /api/posts/<id>/like/
        """
        post = self.get_object()
        user = request.user
        
        if post.liked_by.filter(id=user.id).exists():
            # Unlike the post
            post.liked_by.remove(user)
            message = 'Post unliked'
        else:
            # Like the post
            post.liked_by.add(user)
            message = 'Post liked'
        
        return Response({
            'message': message,
            'likes_count': post.likes_count
        }, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['get', 'post'], permission_classes=[IsAuthenticatedOrReadOnly])
    def comments(self, request, pk=None):
        """
        Get comments for a post or create a new comment
        GET /api/posts/<id>/comments/
        POST /api/posts/<id>/comments/
        """
        post = self.get_object()
        
        if request.method == 'GET':
            comments = post.comments.all()
            serializer = CommentSerializer(comments, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        elif request.method == 'POST':
            serializer = CommentSerializer(
                data=request.data,
                context={'request': request, 'post': post}
            )
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

