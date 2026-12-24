from django.test import TestCase
from account.models import User
from booking_manager.models import Booking, BookingService
from django.utils import timezone
from datetime import timedelta
from django.core.exceptions import ValidationError



class TestBookingModel(TestCase):

    def test_create_object(self):
        # Создание объекта бронирования с различными, в том числе и необязательными, полями
        # Создаем пользователя
        test_user_email = 'test@test.com'
        test_user_password = 'test'
        self.user = User.objects.create_user(email=test_user_email, password=test_user_password)
        self.client_profile = self.user.client

        # Создаем барбера
        test_user2_email = 'test2@test.com'
        test_user2_password = 'test2'
        self.user2 = User.objects.create_user(email=test_user2_email, password=test_user2_password, is_staff = True)
        self.barber = self.user2.barber

        # Создаем услугу
        self.service = BookingService.objects.create(name='Стрижка', price=50, duration_minute=30)

        # Создаем бронирование
        test_book_name = 'test_name'
        test_book_visit_time = (timezone.now() + timedelta(days=1)).replace(hour=14, minute=0)
        test_book_service = self.service
        test_barber = self.barber
        test_client = self.client_profile

        self.booking = Booking.objects.create(
            name=test_book_name,
            visit_time=test_book_visit_time,
            booking_service=test_book_service,
            barber=test_barber,
            client=test_client
        )
        # Проверяем наличие объекта
        self.assertEqual(Booking.objects.count(), 1)
        self.assertEqual(self.booking.name, test_book_name)
        self.assertEqual(self.booking.booking_service, test_book_service)
        self.assertEqual(self.booking.barber, test_barber)
        self.assertEqual(self.booking.client, test_client)


    def test_create_object_with_minimal_data(self):
        # Создание объекта бронирования с единственным обязательным полем
        test_book_name = 'test_name'
        self.booking = Booking.objects.create(name=test_book_name)
        # Проверяем наличие объекта
        self.assertEqual(Booking.objects.count(), 1)
        self.assertEqual(self.booking.name, test_book_name)


    def test_check_string_representation(self):
        # Проверка строкового представления
        test_name = 'book_test'
        booking = Booking.objects.create(name=test_name)
        self.assertEqual(str(booking), test_name)


    def test_check_restrictions(self):
        # Проверка кастомного NameValidator (меньше 5 символов)
        test_name = 'abc'
        booking = Booking(name=test_name)
        with self.assertRaises(ValidationError):
            booking.full_clean()

        # Проверка max_length = 30 для поля name
        test_name = 'test' * 10
        booking = Booking(name=test_name)
        with self.assertRaises(ValidationError):
            booking.full_clean()

        # Проверка уникальности unique=True (при валидной длине от 5 до 30)
        Booking.objects.create(name='valid_name')
        test_name = 'valid_name'
        booking = Booking(name=test_name)
        with self.assertRaises(ValidationError):
            booking.full_clean()

        # Проверка max_length = 100 для поля description
        test_name = 'valid_new_name'
        test_description = 'test' * 100
        booking = Booking(name=test_name, description=test_description)
        with self.assertRaises(ValidationError):
            booking.full_clean()








