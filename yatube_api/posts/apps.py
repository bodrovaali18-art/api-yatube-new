"""Posts application configuration."""

from django.apps import AppConfig


class PostsConfig(AppConfig):
    """Configuration for posts application."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'posts'
