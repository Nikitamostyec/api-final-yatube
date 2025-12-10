from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """Разрешение на изменение только автору объекта, остальным чтение."""

    def has_permission(self, request, view):
        # Разрешаем чтение всем, включая неаутентифицированных
        if request.method in permissions.SAFE_METHODS:
            return True
        # Для изменения требуется аутентификация
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.author == request.user


class IsAuthenticated(permissions.BasePermission):
    """
    Разрешение на доступ к эндпоинту /follow/
    только для авторизованных пользователей.
    """

    def has_permission(self, request, view):
        return request.user.is_authenticated
