"""Представления API для публикаций, групп и комментариев."""

from rest_framework import viewsets
from rest_framework.exceptions import PermissionDenied

from posts.models import Comment, Group, Post
from .serializers import (
    CommentSerializer,
    GroupSerializer,
    PostSerializer,
)


class PostViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с публикациями."""

    queryset = Post.objects.all()
    serializer_class = PostSerializer

    def perform_create(self, serializer):
        """Назначает автора новой публикации."""
        serializer.save(author=self.request.user)

    def perform_update(self, serializer):
        """Разрешает изменять только собственные публикации."""
        if serializer.instance.author != self.request.user:
            raise PermissionDenied(
                'Изменение чужого контента запрещено!'
            )
        serializer.save()

    def perform_destroy(self, instance):
        """Разрешает удалять только собственные публикации."""
        if instance.author != self.request.user:
            raise PermissionDenied(
                'Удаление чужого контента запрещено!'
            )
        instance.delete()


class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet для просмотра групп."""

    queryset = Group.objects.all()
    serializer_class = GroupSerializer


class CommentViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с комментариями."""

    serializer_class = CommentSerializer

    def get_queryset(self):
        """Возвращает комментарии выбранной публикации."""
        return Comment.objects.filter(post_id=self.kwargs['post_id'])

    def perform_create(self, serializer):
        """Создаёт комментарий от имени текущего пользователя."""
        post = Post.objects.get(pk=self.kwargs['post_id'])
        serializer.save(author=self.request.user, post=post)

    def perform_update(self, serializer):
        """Разрешает изменять только собственные комментарии."""
        if serializer.instance.author != self.request.user:
            raise PermissionDenied(
                'Изменение чужого комментария запрещено!'
            )
        serializer.save()

    def perform_destroy(self, instance):
        """Разрешает удалять только собственные комментарии."""
        if instance.author != self.request.user:
            raise PermissionDenied(
                'Удаление чужого комментария запрещено!'
            )
        instance.delete()
