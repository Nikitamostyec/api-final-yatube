from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """
    Разрешение на изменение только автору объекта, остальным чтение.

    Проверка аутентификации стандартному IsAuthenticatedOrReadOnly.
    """

    def has_object_permission(self, request, view, obj):
        save = permissions.SAFE_METHODS
        return request.method in save or obj.author == request.user
