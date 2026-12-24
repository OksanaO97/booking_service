from rest_framework import serializers
from booking_manager.models import Product



# сериализатор для модели Product
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'description',
            'price',
            'amount',
            'bookings',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'bookings', 'created_at', 'updated_at']
