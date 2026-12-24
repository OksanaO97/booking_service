from rest_framework import serializers
from datetime import date
from account.models import Client
from django.contrib.auth import get_user_model
from .barber import UserShortSerializer

User = get_user_model()

# сериализатор для модели Client
class ClientSerializer(serializers.Serializer):
    user = UserShortSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='user', write_only=True)
    id = serializers.IntegerField(read_only=True)
    status= serializers.CharField()
    date_of_birth = serializers.DateField()

    def validate_date_of_birth(self, value):
        if value > date.today():
            raise serializers.ValidationError('Дата рождения не может быть в будущем')
        age = date.today().year - value.year
        if age < 3:
            raise serializers.ValidationError('Возраст клиента не может быть меньше 3 лет')
        if age > 100:
            raise serializers.ValidationError('Возраст клиента не может превышать 100 лет')
        return value

    def create(self, validated_data):
        return Client.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.user = validated_data.get('user', instance.user)
        instance.status = validated_data.get('status', instance.status)
        instance.date_of_birth = validated_data.get('date_of_birth', instance.date_of_birth)
        instance.save()
        return instance


