from rest_framework.permissions import BasePermission, SAFE_METHODS




class CommentPermission(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return obj.client is not None and obj.client.user == request.user









