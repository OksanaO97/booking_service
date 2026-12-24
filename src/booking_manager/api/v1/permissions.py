from rest_framework.permissions import BasePermission




class CommentPermission(BasePermission):
        message = 'Вы можете изменять или удалять только свои комментарии.'

        def has_permission(self, request, view):
            if request.method == 'GET':
                return True
            return bool(request.user and request.user.is_authenticated)

        def has_object_permission(self, request, view, obj):
            if request.method == 'GET':
                return True
            if request.method in ['PUT', 'PATCH', 'DELETE']:
                return obj.client is not None and obj.client.user == request.user
            return False







