from .barber import BarberDetailView, BarberViewList
# from .booking import BookingDetailView, BookingViewList
from .booking_service import (
    BookingServiceDetailView,
    BookingServiceViewList,
)
from .client import ClientDetailView, ClientViewList
from .comment import CommentDetailView, CommentViewList
from .product import ProductDetailView, ProductViewList
from .periodic_task import PeriodicTaskViewSet

__all__ = [
    'BarberViewList',
    'BarberDetailView',
    # 'BookingViewList',
    # 'BookingDetailView',
    'BookingServiceViewList',
    'BookingServiceDetailView',
    'ClientViewList',
    'ClientDetailView',
    'CommentViewList',
    'CommentDetailView',
    'ProductViewList',
    'ProductDetailView',
    'PeriodicTaskViewSet'
]
