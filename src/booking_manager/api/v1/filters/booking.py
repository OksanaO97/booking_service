from booking_manager.models import Booking
import django_filters


class BookingFilter(django_filters.FilterSet):
    class Meta:
        model = Booking
        fields = {
            'is_active': ['exact', 'in'],
            'created_at': ['lte', 'gte'],
            'updated_at': ['lte', 'gte'],
            'visit_time': ['lte', 'gte'],
        }
