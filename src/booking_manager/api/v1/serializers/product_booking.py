from booking_manager.models import ProductBooking
from rest_framework import serializers



# сериализатор для модели ProductBooking
class ProductBookingSerializer(serializers.ModelSerializer):
    booking_name = serializers.CharField(source='booking.name', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    class Meta:
        model = ProductBooking
        fields = [
            'id',
            'booking_name',
            'product_name',
            'product',
            'booking',
            'quantity',
            'total_price',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'total_price']

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError('Количество покупаемых товаров должно быть больше 0')
        return value
