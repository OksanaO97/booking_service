from django_celery_beat.models import PeriodicTask
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from ..serializers import PeriodicTaskSerializer
from booking_manager.api.v1.serializers.periodic_task import ALLOWED_TASKS
from drf_spectacular.utils import extend_schema


ALLOWED_TASK_NAMES = [task_name for task_name, _ in ALLOWED_TASKS]


class PeriodicTaskViewSet(viewsets.ModelViewSet):

    queryset = PeriodicTask.objects.filter(task__in=ALLOWED_TASK_NAMES).select_related('interval', 'crontab').order_by('-id')
    serializer_class = PeriodicTaskSerializer
    permission_classes = [IsAdminUser]

    @action(methods=['POST'], detail=True)
    @extend_schema(request=None, responses={200: PeriodicTaskSerializer})
    def enable(self, request, pk=None):
        task = self.get_object()
        task.enabled = True
        task.save(update_fields=['enabled'])
        serializer=self.get_serializer(task)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(methods=['POST'], detail=True)
    @extend_schema(request=None, responses={200: PeriodicTaskSerializer})
    def  disable(self, request, pk=None):
        task = self.get_object()
        task.enabled = False
        task.save(update_fields=['enabled'])
        serializer=self.get_serializer(task)
        return Response(serializer.data, status=status.HTTP_200_OK)



