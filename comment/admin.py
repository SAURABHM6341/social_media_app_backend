from django.contrib import admin
from .models import Comment


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'post', 'text', 'created_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('text', 'user__user_name', 'post__title')
    readonly_fields = ('created_at', 'updated_at')

