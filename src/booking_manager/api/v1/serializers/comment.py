from rest_framework import serializers
from booking_manager.models import Comment






# сериализатор для модели Comment
class CommentSerializer(serializers.ModelSerializer):
    booking_name = serializers.CharField(source='booking.name', read_only=True)
    client_name = serializers.CharField(source='client.user.first_name', read_only=True)
    barber_name = serializers.CharField(source='barber.user.first_name', read_only=True)
    class Meta:
        model = Comment
        fields = [
            'id',
            'rating',
            'text',
            'photo',
            'is_published',
            'client_name',
            'client',
            'barber',
            'barber_name',
            'booking_name',
            'booking',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'client']

    def validate_rating(self, value):
        if value <= 0:
            raise serializers.ValidationError('Оценка должна быть больше 0')
        if value > 5:
            raise serializers.ValidationError('Оценка должна быть не больше 5')
        return value
