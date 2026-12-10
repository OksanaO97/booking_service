from booking_manager.models import BookingService
from ..serializers import  BookingServiceSerializer
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView





class BookingServiceViewList(ListCreateAPIView):
    queryset = BookingService.objects.all()
    serializer_class = BookingServiceSerializer

class  BookingServiceDetailView(RetrieveUpdateDestroyAPIView):
    queryset = BookingService.objects.all()
    serializer_class = BookingServiceSerializer