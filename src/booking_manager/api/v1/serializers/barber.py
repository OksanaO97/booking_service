from account.models import Barber
from django.contrib.auth import get_user_model
from booking_manager.models import  Barbershop
from rest_framework import serializers


User = get_user_model()

# сериализатор для модели Barber
class BarbershopShortSerializer(serializers.Serializer):
    name = serializers.CharField()

class UserShortSerializer(serializers.Serializer):
    username = serializers.CharField()
    first_name = serializers.CharField()
    last_name = serializers.CharField()


class BarberSerializer(serializers.Serializer):
    barbershop = BarbershopShortSerializer(read_only=True)
    barbershop_id = serializers.PrimaryKeyRelatedField(queryset=Barbershop.objects.all(), source='barbershop', write_only=True)
    user = UserShortSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='user', write_only=True)
    id = serializers.IntegerField(read_only=True)
    rating = serializers.FloatField()
    experience_year  = serializers.IntegerField(min_value=1, max_value=15)

    def create(self, validated_data):
        return Barber.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.barbershop = validated_data.get('barbershop', instance.barbershop)
        instance.user= validated_data.get('user', instance.user)
        instance.rating = validated_data.get('rating', instance.rating)
        instance.experience_year = validated_data.get('experience_year', instance.experience_year)
        instance.save()
        return instance