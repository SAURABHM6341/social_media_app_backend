from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'owner', 'likes_count', 'comments_count', 'created_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('title', 'content', 'owner__user_name')
    readonly_fields = ('created_at', 'updated_at', 'likes_count', 'comments_count')
    filter_horizontal = ('liked_by',)
    
    def likes_count(self, obj):
        return obj.likes_count
    likes_count.short_description = 'Likes'
    
    def comments_count(self, obj):
        return obj.comments_count
    comments_count.short_description = 'Comments'

