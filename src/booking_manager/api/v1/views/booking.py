from booking_manager.models import Booking
from ..serializers import BookingSerializer
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView




class BookingViewList(ListCreateAPIView):
    serializer_class = BookingSerializer

    def get_queryset(self):
        queryset = Booking.objects.all_optimize()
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

class BookingDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Booking.objects.all_optimize()
    serializer_class = BookingSerializer