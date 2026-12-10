from booking_manager.models import Booking
from ..serializers import BookingDetailSerializer, BookingCreateSerializer,BookingUpdateSerializer, BookingListSerializer
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework import mixins, viewsets
from rest_framework.viewsets import GenericViewSet
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema
from rest_framework.response import Response
from rest_framework.decorators import action
from booking_manager.api.v1.filters.booking import BookingFilter
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import AllowAny, IsAdminUser
from django.utils import timezone





class BookingViewSet(viewsets.ModelViewSet):

    queryset = Booking.objects.all_optimize()
    serializer_class = BookingDetailSerializer
    filterset_class = BookingFilter
    # filtering (?ordering= , ?search=)
    search_fields = ['name', 'description']
    ordering_fields = ['created_at', 'visit_time']

    def get_serializer_class(self):
        if self.action == 'list':
            return BookingListSerializer
        if self.action == 'retrieve':
            return BookingDetailSerializer
        if self.action == 'create':
            return BookingCreateSerializer
        if self.action in ['update', 'partial_update']:
            return BookingUpdateSerializer
        return BookingDetailSerializer


    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Booking.objects.none()

        queryset = Booking.objects.all_optimize()
        if self.request.user.is_staff or self.request.user.is_superuser:
            client = self.request.query_params.get('client')
            barber = self.request.query_params.get('barber')
            is_active = self.request.query_params.get('is_active')

            if client:
                queryset = queryset.filter(client_id=client)
            if barber:
                queryset = queryset.filter(barber_id=barber)
            if is_active is not None:
                queryset = queryset.filter(is_active=is_active.lower() == 'true')

            return queryset

        else:
            return Booking.objects.all_optimize().filter(client__user=self.request.user)


    @action(methods=['GET'], detail=False, url_path='my_bookings')
    @extend_schema(responses={200:BookingListSerializer})
    def my_bookings(self, request, *args, **kwargs):
        queryset = self.get_queryset().filter(client__user=request.user)
        queryset = self.filter_queryset(queryset)

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = BookingListSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = BookingListSerializer(queryset, many=True)
        return Response(data=serializer.data, status=200)



    @action(methods=['GET'], detail=False, url_path='active')
    @extend_schema(responses={200:BookingListSerializer})
    def active(self, request, *args, **kwargs):
        queryset = self.get_queryset().filter(is_active=True)
        queryset = self.filter_queryset(queryset)

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = BookingListSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = BookingListSerializer(queryset, many=True)
        return Response(data=serializer.data, status=200)



    @action(methods=['POST', 'PATCH'], detail=True, url_path='cancel')
    @extend_schema(request=None, responses={200:BookingDetailSerializer})
    def cancel(self, request, *args, **kwargs):
        booking = self.get_object()
        if not booking.is_active:
            raise ValidationError('Бронирование уже отменено')
        if booking.visit_time and booking.visit_time < timezone.now():
            raise ValidationError('Нельзя отменить прошедшее бронирование')
        booking.is_active=False
        booking.save(update_fields=['is_active'])
        serializer = BookingDetailSerializer(booking)
        return Response(serializer.data, status=200)



    @action(methods=['POST', 'PATCH'], detail=True, url_path='confirm')
    @extend_schema(request=None, responses={200:BookingDetailSerializer})
    def confirm(self, request, *args, **kwargs):
        booking = self.get_object()
        if booking.visit_time and booking.visit_time < timezone.now():
            raise ValidationError('Нельзя подтвердить прошедшее бронирование')
        if booking.is_active:
            raise ValidationError('Бронирование уже подтверждено')
        booking.is_active = True
        booking.save(update_fields=['is_active'])
        serializer = BookingDetailSerializer(booking)
        return Response(serializer.data, status=200)


    def perform_create(self, serializer):
        if not hasattr(self.request.user, 'client'):
            raise ValidationError('Только клиент может создавать бронирования')
        serializer.save(client=self.request.user.client)























































# class BookingViewSet(
#     mixins.CreateModelMixin,
#     mixins.DestroyModelMixin,
#     mixins.UpdateModelMixin,
#     mixins.ListModelMixin,
#     mixins.RetrieveModelMixin,
#     GenericViewSet
# ):
#
#     queryset = Booking.objects.all_optimize()
#     serializer_class = BookingSerializer
#     filterset_class = BookingFilter
#     # filtering
#     search_fields = ['name', 'description']
#     ordering_fields = ['created_at', 'visit_time']
#
#
#
#     def get_serializer_class(self):
#         if self.action == 'create':
#             return BookingCreateSerializer
#         if self.action in ['update', 'partial_update']:
#             return BookingUpdateSerializer
#         return BookingSerializer
#
#
#
#     def get_queryset(self):
#         if getattr(self, 'swagger_fake_view', False):
#             return Booking.objects.none()
#
#         queryset = Booking.objects.all_optimize()
#         if self.request.user.is_staff or self.request.user.is_superuser:
#             client = self.request.query_params.get('client')
#             barber = self.request.query_params.get('barber')
#             is_active = self.request.query_params.get('is_active')
#
#             if client:
#                 queryset = queryset.filter(client_id=client)
#             if barber:
#                 queryset = queryset.filter(barber_id=barber)
#             if is_active is not None:
#                 queryset = queryset.filter(is_active=is_active.lower() == 'true')
#
#             return queryset
#
#         else:
#             return Booking.objects.all_optimize().filter(client__user=self.request.user)
#
#     def list(self, request, *args, **kwargs):
#         return super().list(request, *args, **kwargs)
#
#
#     @action(methods=['GET'], detail=False, url_path=r'booking_filter/(?P<client_id>\d+)')
#     @extend_schema(responses={200:BookingSerializer})
#     def list_filter_client(self, request, client_id=None, *args, **kwargs):
#         queryset = self.get_queryset().filter(client_id=client_id)
#         queryset = self.filter_queryset(queryset)
#         serializer = BookingSerializer(queryset, many=True)
#         return Response(data=serializer.data, status=200)
#
#     @extend_schema(request=BookingCreateSerializer, responses={201: None}, methods=["POST"])
#     def create(self, request, *args, **kwargs):
#         return super().create(request, *args, **kwargs)
#
#     def retrieve(self, request, *args, **kwargs):
#         return super().retrieve(request, *args, **kwargs)
#
#
#     @extend_schema(request=BookingUpdateSerializer, responses={200: None}, methods=['PUT'],
#     )
#     def update(self, request, *args, **kwargs):
#         return super().update(request, *args, **kwargs)
#
#     @extend_schema(request=BookingUpdateSerializer, responses={200: None}, methods=['PATCH'],
#     )
#     def partial_update(self, request, *args, **kwargs):
#         return super().partial_update(request, *args, **kwargs)
#
#
#
#     def destroy(self, request, *args, **kwargs):
#         return super().destroy(request, *args, **kwargs)





# class BookingViewList(ListCreateAPIView):
#     serializer_class = BookingSerializer
#
#     def get_queryset(self):
#         queryset = Booking.objects.all_optimize()
#         client = self.request.query_params.get('client')
#         barber = self.request.query_params.get('barber')
#         is_active = self.request.query_params.get('is_active')
#
#         if client:
#             queryset = queryset.filter(client_id=client)
#         if barber:
#             queryset = queryset.filter(barber_id=barber)
#         if is_active is not None:
#             queryset = queryset.filter(is_active=is_active.lower() == 'true')
#
#         return queryset
#
# class BookingDetailView(RetrieveUpdateDestroyAPIView):
#     queryset = Booking.objects.all_optimize()
#     serializer_class = BookingSerializer