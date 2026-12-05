from rest_framework import serializers
from booking_manager.models import Barbershop


# сериализатор для модели Barbershop
class BarbershopSerializer(serializers.ModelSerializer):
    class Meta:
        model = Barbershop
        fields = [
            'id',
            'name',
            'address',
            'phone',
            'description',
            'opening_time',
            'closing_time',
            'is_active',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']