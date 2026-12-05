import base64
import mimetypes
import uuid

from booking_manager.models import Booking, ProductBooking
from django.utils import timezone
from rest_framework import serializers
from .product_booking import ProductBookingSerializer
from django.core.files.base import ContentFile
from rest_framework.exceptions import ValidationError
from booking_manager.validators import BookingNameValidatorMixin





class Base64FileField(serializers.FileField):
    """Поле DRF для приёма любого файла в байтовом формате (Base64 / bytes / list of ints)."""

    def to_internal_value(self, data):
        # 1. Если передан словарь {"filename": "doc.pdf", "content": "<base64>"}
        if isinstance(data, dict):
            file_name = data.get('filename')
            file_data = data.get('content')
            if not file_data:
                raise serializers.ValidationError(
                    'Поле content (base64) обязательно.'
                )
            return self._decode_base64(file_data, file_name)

        # 2. Если передан массив байтов (например, [72, 101, 108, 108, 111])
        if isinstance(data, list):
            try:
                raw_bytes = bytes(data)
            except (TypeError, ValueError):
                raise serializers.ValidationError(
                    'Некорректный список байтов.'
                )
            return ContentFile(raw_bytes, name=f'{uuid.uuid4().hex}.bin')

        # 3. Если передана строка в Base64 (с префиксом data:...;base64, или без него)
        if isinstance(data, str):
            return self._decode_base64(data)

        # 4. Если передан обычный файл через multipart/form-data
        return super().to_internal_value(data)

    def _decode_base64(self, data_str, custom_filename=None):
        file_ext = '.bin'
        if ';base64,' in data_str:
            header, data_str = data_str.split(';base64,', 1)
            mime_type = header.replace('data:', '')
            guessed_ext = mimetypes.guess_extension(mime_type)
            if guessed_ext:
                file_ext = guessed_ext

        try:
            decoded_file = base64.b64decode(data_str, validate=True)
        except Exception:
            raise serializers.ValidationError(
                'Некорректные байты файла в формате Base64.'
            )

        file_name = custom_filename or f'{uuid.uuid4().hex}{file_ext}'
        return ContentFile(decoded_file, name=file_name)


# сериализатор для деталей бронирования retrieve
class BookingDetailSerializer(serializers.ModelSerializer):
    attachment_file = Base64FileField(required=False, allow_null=True)
    products = ProductBookingSerializer(source='productbooking_set', many=True, read_only=True)
    barber_name = serializers.CharField(source='barber.user.first_name', read_only=True)
    client_name = serializers.CharField(source='client.user.first_name', read_only=True)
    service_name = serializers.CharField(source='booking_service.name', read_only=True)
    class Meta:
        model = Booking
        fields = [
            'id',
            'name',
            'is_active',
            'visit_time',
            'description',
            'photo',
            'barber',
            'barber_name',
            'attachment_file',
            'client',
            'client_name',
            'booking_service',
            'service_name',
            'products',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'client']

    def validate_visit_time(self, value):
        if value and value < timezone.now():
            raise serializers.ValidationError('Время бронирования не может быть в прошлом')
        return value





# сериализатор для списка бронирований list
class BookingListSerializer(serializers.ModelSerializer):
    barber_name = serializers.CharField(source='barber.user.first_name', read_only=True)
    client_name = serializers.CharField(source='client.user.first_name', read_only=True)
    service_name = serializers.CharField(source='booking_service.name', read_only=True)
    class Meta:
        model = Booking
        fields = [
            'id',
            'name',
            'is_active',
            'visit_time',
            'barber_name',
            'client_name',
            'service_name',
        ]
        read_only_fields = ['id',]





# сериализатор для создания бронирования create
class BookingCreateSerializer(BookingNameValidatorMixin, serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = [
            'name',
            'is_active',
            'description',
            'visit_time',
            'barber',
            'booking_service'
        ]

    def validate_visit_time(self, value):
        if value and value < timezone.now():
            raise serializers.ValidationError('Время бронирования не может быть в прошлом')
        return value



# сериализатор для изменения бронирования update, partial_update
class BookingUpdateSerializer(BookingNameValidatorMixin, serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = [
            'name',
            'is_active',
            'visit_time',
            'description',
        ]

    def validate_visit_time(self, value):
        if value and value < timezone.now():
            raise serializers.ValidationError('Время бронирования не может быть в прошлом')
        return value


