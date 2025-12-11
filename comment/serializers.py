from rest_framework import serializers
from .models import Comment
from django.contrib.auth import get_user_model

User = get_user_model()


class CommentSerializer(serializers.ModelSerializer):
    """Serializer for Comment model"""
    user = serializers.ReadOnlyField(source='user.user_name')
    user_id = serializers.ReadOnlyField(source='user.id')
    
    class Meta:
        model = Comment
        fields = ['id', 'user', 'user_id', 'text', 'created_at', 'updated_at']
        read_only_fields = ['id', 'user', 'user_id', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        """Create comment with authenticated user"""
        user = self.context['request'].user
        post = self.context['post']
        comment = Comment.objects.create(user=user, post=post, **validated_data)
        return comment
