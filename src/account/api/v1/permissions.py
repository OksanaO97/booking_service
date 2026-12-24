from django.core.cache import caches
from rest_framework import permissions


redis_cache = caches["redis"]


class IsNotBlacklisted(permissions.BasePermission):
    message = "Этот токен находится в чёрном списке (вы уже вышли из системы)."

    def has_permission(self, request, view):
        if not request.auth or not isinstance(request.auth, dict):
            if not hasattr(request.auth, "get"):
                return True

        jti = request.auth.get("jti")
        if jti and redis_cache.get(f"blacklist_{jti}"):
            return False

        return True
