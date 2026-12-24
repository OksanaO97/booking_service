from django.test import TestCase
from account.models import User
from booking_manager.models import BookingService, Booking, Comment
from django.utils import timezone
from datetime import timedelta
from booking_manager.forms.booking import BookingForm
from booking_manager.forms.comment import CommentForm




class TestBookingForm(TestCase):
    def setUp(self):

        # Создаем барбера
        test_user2_email = 'test2@test.com'
        test_user2_password = 'test2'
        self.user2 = User.objects.create_user(email=test_user2_email, password=test_user2_password, is_staff=True)
        self.barber = self.user2.barber

        # Создаем услугу
        self.service = BookingService.objects.create(name='Стрижка', price=50, duration_minute=30)

    def test_check_valid_booking_form(self):
        # Проверяем наши данные через форму бронирования
        test_book_name = 'test_name'
        test_book_visit_time = (timezone.now() + timedelta(days=1)).replace(hour=14, minute=0).strftime('%Y-%m-%dT%H:%M')
        test_book_service = self.service.id
        test_barber = self.barber.id

        data = {
            'name': test_book_name,
            'visit_time': test_book_visit_time,
            'booking_service': test_book_service,
            'barber': test_barber,
        }

        form = BookingForm(data=data)
        self.assertTrue(form.is_valid(), form.errors)
        booking = form.save()
        self.assertEqual(Booking.objects.count(), 1)
        self.assertEqual(booking.name, test_book_name)
        self.assertEqual(booking.booking_service, self.service)
        self.assertEqual(booking.barber, self.barber)

    def test_missing_required_booking_field(self):
        # Проверяем отсутствие обязательного поля
        test_book_name = 'test_name'
        test_book_visit_time = (timezone.now() + timedelta(days=1)).replace(hour=14, minute=0).strftime(
            '%Y-%m-%dT%H:%M')
        test_barber = self.barber.id

        data = {
            'name': test_book_name,
            'visit_time': test_book_visit_time,
            'barber': test_barber,
        }

        form = BookingForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('booking_service', form.errors)
        self.assertEqual(Booking.objects.count(), 0)

    def test_check_invalid_booking_data(self):
        # Проверяем некорректные значения поля
        test_book_name = 'test_name'
        test_book_visit_time = (timezone.now() - timedelta(days=1)).replace(hour=14, minute=0).strftime(
            '%Y-%m-%dT%H:%M')
        test_book_service = self.service.id
        test_barber = self.barber.id

        data = {
            'name': test_book_name,
            'visit_time': test_book_visit_time,
            'booking_service': test_book_service,
            'barber': test_barber,
        }

        form = BookingForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('visit_time', form.errors)
        self.assertEqual(Booking.objects.count(), 0)


class TestCommentForm(TestCase):
    def setUp(self):

        # Создаем барбера
        test_user2_email = 'test2@test.com'
        test_user2_password = 'test2'
        self.user2 = User.objects.create_user(email=test_user2_email, password=test_user2_password, is_staff=True)
        self.barber = self.user2.barber

        # Создаем бронирование
        self.booking = Booking.objects.create(name='test_booking', barber=self.barber)

    def test_check_valid_comment_form(self):
        # Проверяем наши данные через форму комментариев
        test_rating = 4
        test_text = 'Спасибо за идеальную стрижку. Все было отлино!'
        test_barber = self.barber.id

        data = {
            'barber': test_barber,
            'rating': test_rating ,
            'text': test_text,
        }

        form = CommentForm(data=data)
        self.assertTrue(form.is_valid(), form.errors)

        comment = form.save(commit=False)
        comment.booking = self.booking
        comment.save()

        self.assertEqual(Comment.objects.count(), 1)
        self.assertEqual(comment.text, test_text)
        self.assertEqual(comment.rating, test_rating)
        self.assertEqual(comment.barber, self.barber)

    def test_missing_required_comment_field(self):
        # Проверяем отсутствие обязательного поля
        test_rating = 4
        test_text = 'Спасибо за идеальную стрижку. Все было отлино!'

        data = {
            'rating': test_rating,
            'text': test_text,
        }

        form = CommentForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('barber', form.errors)
        self.assertEqual(Comment.objects.count(), 0)

    def test_check_invalid_comment_data(self):
        # Проверяем некорректные значения поля
        test_rating = 'five'
        test_text = 'Спасибо за идеальную стрижку. Все было отлино!'
        test_barber = self.barber.id

        data = {
            'barber': test_barber,
            'rating': test_rating,
            'text': test_text,
        }

        form = CommentForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('rating', form.errors)
        self.assertEqual(Comment.objects.count(), 0)




















