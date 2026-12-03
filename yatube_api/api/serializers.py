"""Сериализаторы моделей приложения API."""

from rest_framework import serializers

from posts.models import Comment, Group, Post


class PostSerializer(serializers.ModelSerializer):
    """Сериализатор публикаций."""

    author = serializers.SlugRelatedField(
        read_only=True,
        slug_field='username'
    )

    class Meta:
        """Настройки сериализатора публикаций."""

        model = Post
        fields = (
            'id', 'text', 'author', 'image', 'group', 'pub_date'
        )


class GroupSerializer(serializers.ModelSerializer):
    """Сериализатор групп."""

    class Meta:
        """Настройки сериализатора групп."""

        model = Group
        fields = ('id', 'title', 'slug', 'description')


class CommentSerializer(serializers.ModelSerializer):
    """Сериализатор комментариев."""

    author = serializers.SlugRelatedField(
        read_only=True,
        slug_field='username'
    )

    class Meta:
        """Настройки сериализатора комментариев."""

        model = Comment
        fields = ('id', 'author', 'post', 'text', 'created')
        read_only_fields = ('post',)
