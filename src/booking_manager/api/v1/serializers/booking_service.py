from rest_framework import serializers
from booking_manager.models import BookingService

# сериализатор для модели BookingService
class BookingServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookingService
        fields = [
            'id',
            'category',
            'name',
            'description',
            'price',
            'duration_minute',
            'is_active',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
