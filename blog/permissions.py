from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Разрешить запись/удаление только владельцу.
    """

    def has_object_permission(self, request, view, obj):
        # Все могут читать (GET, HEAD, OPTIONS)
        if request.method in permissions.SAFE_METHODS:
            return True
        # Иначе только владелец объекта
        return getattr(obj, 'author', None) == request.user
