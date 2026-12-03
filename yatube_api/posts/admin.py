"""Admin configuration for posts."""

from django.contrib import admin

from .models import Comment, Group, Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Post administration."""

    list_display = ('id', 'text', 'author', 'pub_date')
    search_fields = ('text',)


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    """Group administration."""

    list_display = ('id', 'title', 'slug')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """Comment administration."""

    list_display = ('id', 'author', 'post', 'created')
