from django.urls import path, include
from rest_framework import routers
from booking_manager.api.v1.views.booking import BookingViewSet
from .v1.views import (
      BarberDetailView,
      BarberViewList,
      # BookingDetailView,
      BookingServiceDetailView,
      BookingServiceViewList,
      # BookingViewList,
      ClientDetailView,
      ClientViewList,
      CommentDetailView,
      CommentViewList,
      ProductDetailView,
      ProductViewList,
      PeriodicTaskViewSet,
  )


router = routers.DefaultRouter()
router.register(r'bookings', BookingViewSet, basename='bookings')
router.register(r'periodic-tasks', PeriodicTaskViewSet, basename='periodic-tasks')

urlpatterns = [
    path('v1/barbers/', BarberViewList.as_view(), name='barbers_list'),
    path('v1/barbers/<int:pk>/', BarberDetailView.as_view(), name='barbers_detail'),
    path('v1/clients/', ClientViewList.as_view(), name='clients_list'),
    path('v1/clients/<int:pk>/', ClientDetailView.as_view(), name='clients_detail'),
    # path('v1/bookings/', BookingViewList.as_view(), name='bookings_list'),
    # path('v1/bookings/<int:pk>/', BookingDetailView.as_view(), name='bookings_detail'),
    path('v1/services/', BookingServiceViewList.as_view(), name='services_list'),
    path('v1/services/<int:pk>/', BookingServiceDetailView.as_view(), name='services_detail'),
    path('v1/products/', ProductViewList.as_view(), name='products_list'),
    path('v1/products/<int:pk>/', ProductDetailView.as_view(), name='products_detail'),
    path('v1/comments/', CommentViewList.as_view(), name='comments_list'),
    path('v1/comments/<int:pk>/', CommentDetailView.as_view(), name='comments_detail'),
    path('v1/', include(router.urls)),
]


