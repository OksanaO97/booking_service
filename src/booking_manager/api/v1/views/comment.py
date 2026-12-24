from booking_manager.models import  Comment
from ..serializers import  CommentSerializer
from rest_framework.exceptions import ValidationError
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from ..permissions import CommentPermission
from rest_framework.permissions import IsAuthenticatedOrReadOnly




class CommentViewList(ListCreateAPIView):
    queryset = Comment.objects.select_related('booking', 'client__user', 'barber__user').all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        if not hasattr(self.request.user, 'client'):
            raise ValidationError('Только клиент может оставлять отзывы')
        serializer.save(client=self.request.user.client)


class  CommentDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.select_related('booking', 'client__user', 'barber__user').all()
    serializer_class = CommentSerializer
    permission_classes = [CommentPermission]

