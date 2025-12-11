from rest_framework import serializers
from .models import Post
from django.contrib.auth import get_user_model

User = get_user_model()


class PostSerializer(serializers.ModelSerializer):
    """Serializer for Post model with additional computed fields"""
    owner = serializers.ReadOnlyField(source='owner.user_name')
    likes_count = serializers.ReadOnlyField()
    comments_count = serializers.ReadOnlyField()
    posted_image = serializers.ImageField(required=False, allow_null=True)
    
    class Meta:
        model = Post
        fields = [
            'id', 
            'title', 
            'content', 
            'posted_image', 
            'owner', 
            'likes_count',
            'comments_count',
            'created_at', 
            'updated_at'
        ]
        read_only_fields = ['id', 'owner', 'created_at', 'updated_at', 'likes_count', 'comments_count']


class PostDetailSerializer(serializers.ModelSerializer):
    """Detailed serializer for Post with more information"""
    owner = serializers.SerializerMethodField()
    likes_count = serializers.ReadOnlyField()
    comments_count = serializers.ReadOnlyField()
    is_liked = serializers.SerializerMethodField()
    
    class Meta:
        model = Post
        fields = [
            'id',
            'title',
            'content',
            'posted_image',
            'owner',
            'likes_count',
            'comments_count',
            'is_liked',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'owner', 'created_at', 'updated_at']
    
    def get_owner(self, obj):
        """Return owner details"""
        return {
            'id': obj.owner.id,
            'user_name': obj.owner.user_name,
            'email': obj.owner.email
        }
    
    def get_is_liked(self, obj):
        """Check if current user has liked this post"""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.liked_by.filter(id=request.user.id).exists()
        return False
