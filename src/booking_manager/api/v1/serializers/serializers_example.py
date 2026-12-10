from rest_framework import serializers
from account.models import Barber, Client
from datetime import date
from booking_manager.models import Booking, BookingService, Product,Comment, Barbershop, ProductBooking
from django.utils import timezone




# сериализатор для модели Barber
# class BarbershopShortSerializer(serializers.Serializer):
#     name = serializers.CharField()
#
# class UserShortSerializer(serializers.Serializer):
#     username = serializers.CharField()
#     first_name = serializers.CharField()
#     last_name = serializers.CharField()
#
#
# class BarberSerializer(serializers.Serializer):
#     barbershop = BarbershopShortSerializer(read_only=True)
#     barbershop_id = serializers.IntegerField(write_only=True)
#     user = UserShortSerializer(read_only=True)
#     user_id = serializers.IntegerField(write_only=True)
#     id = serializers.IntegerField(read_only=True)
#     rating = serializers.FloatField()
#     experience_year  = serializers.IntegerField(min_value=1, max_value=15)
#
#     def create(self, validated_data):
#         return Barber.objects.create(**validated_data)
#
#     def update(self, instance, validated_data):
#         instance.barbershop_id = validated_data.get('barbershop_id', instance.barbershop_id)
#         instance.user_id = validated_data.get('user_id', instance.user_id)
#         instance.rating = validated_data.get('rating', instance.rating)
#         instance.experience_year = validated_data.get('experience_year', instance.experience_year)
#         instance.save()
#         return instance



# сериализатор для модели Client
# class ClientSerializer(serializers.Serializer):
#     user = UserShortSerializer(read_only=True)
#     user_id = serializers.IntegerField(write_only=True)
#     id = serializers.IntegerField(read_only=True)
#     status= serializers.CharField()
#     date_of_birth = serializers.DateField()
#
#     def validate_date_of_birth(self, value):
#         if value > date.today():
#             raise serializers.ValidationError('Дата рождения не может быть в будущем')
#         age = date.today().year - value.year
#         if age < 3:
#             raise serializers.ValidationError('Возраст клиента не может быть меньше 3 лет')
#         if age > 100:
#             raise serializers.ValidationError('Возраст клиента не может превышать 100 лет')
#         return value
#
#     def create(self, validated_data):
#         return Client.objects.create(**validated_data)
#
#     def update(self, instance, validated_data):
#         instance.user_id = validated_data.get('user_id', instance.user_id)
#         instance.status = validated_data.get('status', instance.status)
#         instance.date_of_birth = validated_data.get('date_of_birth', instance.date_of_birth)
#         instance.save()
#         return instance





# # сериализатор для модели ProductBooking
# class ProductBookingSerializer(serializers.ModelSerializer):
#     booking_name = serializers.CharField(source='booking.name', read_only=True)
#     product_name = serializers.CharField(source='product.name', read_only=True)
#     class Meta:
#         model = ProductBooking
#         fields = [
#             'id',
#             'booking_name',
#             'product_name',
#             'product',
#             'booking',
#             'quantity',
#             'total_price',
#             'created_at',
#             'updated_at'
#         ]
#         read_only_fields = ['id', 'created_at', 'updated_at', 'total_price']
#
#     def validate_quantity(self, value):
#         if value <= 0:
#             raise serializers.ValidationError('Количество покупаемых товаров должно быть больше 0')
#         return value
#
#
#
# # сериализатор для модели Booking
# class BookingSerializer(serializers.ModelSerializer):
#     products = ProductBookingSerializer(source='productbooking_set', many=True, read_only=True)
#     barber_name = serializers.CharField(source='barber.user.first_name', read_only=True)
#     client_name = serializers.CharField(source='client.user.first_name', read_only=True)
#     service_name = serializers.CharField(source='booking_service.name', read_only=True)
#     class Meta:
#         model = Booking
#         fields = [
#             'id',
#             'name',
#             'is_active',
#             'visit_time',
#             'description',
#             'photo',
#             'barber',
#             'barber_name',
#             'client',
#             'client_name',
#             'booking_service',
#             'service_name',
#             'products',
#             'created_at',
#             'updated_at'
#         ]
#         read_only_fields = ['id', 'created_at', 'updated_at']
#
#     def validate_visit_time(self, value):
#         if value and value < timezone.now():
#             raise serializers.ValidationError('Время бронирования не может быть в прошлом')
#         return value



# сериализатор для модели BookingService
# class BookingServiceSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = BookingService
#         fields = [
#             'id',
#             'category',
#             'name',
#             'description',
#             'price',
#             'duration_minute',
#             'is_active',
#             'created_at',
#             'updated_at'
#         ]
#         read_only_fields = ['id', 'created_at', 'updated_at']



# # сериализатор для модели Product
# class ProductSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Product
#         fields = [
#             'id',
#             'name',
#             'description',
#             'price',
#             'amount',
#             'bookings',
#             'created_at',
#             'updated_at'
#         ]
#         read_only_fields = ['id', 'bookings', 'created_at', 'updated_at']
#
#
#
# # сериализатор для модели Comment
# class CommentSerializer(serializers.ModelSerializer):
#     booking_name = serializers.CharField(source='booking.name', read_only=True)
#     client_name = serializers.CharField(source='client.user.first_name', read_only=True)
#     barber_name = serializers.CharField(source='barber.user.first_name', read_only=True)
#     class Meta:
#         model = Comment
#         fields = [
#             'id',
#             'rating',
#             'text',
#             'is_published',
#             'client_name',
#             'client',
#             'barber',
#             'barber_name',
#             'booking_name',
#             'booking',
#             'created_at',
#             'updated_at'
#         ]
#         read_only_fields = ['id', 'created_at', 'updated_at']
#
#     def validate_rating(self, value):
#         if value <= 0:
#             raise serializers.ValidationError('Оценка должна быть больше 0')
#         if value > 5:
#             raise serializers.ValidationError('Оценка должна быть не больше 5')
#         return value


# # сериализатор для модели Barbershop
# class BarbershopSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Barbershop
#         fields = [
#             'id',
#             'name',
#             'address',
#             'phone',
#             'description',
#             'opening_time',
#             'closing_time',
#             'is_active',
#             'created_at',
#             'updated_at'
#         ]
#         read_only_fields = ['id', 'created_at', 'updated_at']






# class BookingSerializer(serializers.Serializer):
    # # id = serializers.IntegerField()
    # name = serializers.CharField()
    # is_active = serializers.BooleanField()



    # def create(self, validated_data):
    #     return  Booking.objects.create(**validated_data)
    #
    # def update(self, instance, validated_data):
    #     instance.name = validated_data.get('name', instance.name)
    #     instance.is_active = validated_data.get('is_active', instance.is_active)
    #     instance.save()
    #     return instance

#
# class BookingServiceSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = BookingService
#         fields = ['category', 'name', 'price']
#
#
#
# class BookingListSerializer(serializers.ModelSerializer):
#     booking_service = BookingServiceSerializer(read_only=True)
#     class Meta:
#         model = Booking
#         fields = ['id', 'name', 'is_active', 'booking_service']






