from model_bakery import baker
from rest_framework.test import APIClient, APITestCase
from account.models import User
from booking_manager.models import Booking
from django.utils import timezone
from datetime import timedelta
from django.test import TestCase
from unittest.mock import patch




class TestBookViewSet(APITestCase):
    def setUp(self):
        self.user = baker.make(User)
        self.client = APIClient()
        self.client.force_authenticate(self.user)
        self.booking = baker.make(Booking, client=self.user.client)

    def test_success_list_book(self):
        # Получение списка бронирований. Проверка get-запроса
        path = "/booking_manager/api/v1/bookings/"
        response = self.client.get(path)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['name'], self.booking.name)


    def test_book_post_with_valid_data(self):
        # Проверка post - запроса с валидными данными
        path = "/booking_manager/api/v1/bookings/"
        test_book_visit_time = (timezone.now() + timedelta(days=1)).replace(hour=14, minute=0)
        data = {
            'name': 'testbook',
            'visit_time': test_book_visit_time
        }

        response = self.client.post(path, data=data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Booking.objects.count(), 2)
        self.assertEqual(response.data['name'], 'testbook')


    def test_book_post_with_invalid_data(self):
        # Проверка post - запроса с невалидными данными
        path = "/booking_manager/api/v1/bookings/"
        test_book_visit_time = (timezone.now() + timedelta(days=1)).replace(hour=14, minute=0)
        data = {
            'name': 'invalid_name',
            'visit_time': test_book_visit_time
        }

        response = self.client.post(path, data=data, format='json')
        self.assertIn('name', response.data)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(Booking.objects.count(), 1)


    def test_access_without_authorization(self):
        # Проверяем доступ без авторизации
        self.client = APIClient()
        path = "/booking_manager/api/v1/bookings/"
        response = self.client.get(path)
        self.assertEqual(response.status_code, 401)
        self.assertEqual(Booking.objects.count(), 1)


    def test_user_restrictions(self):
        # Проверяем ограничения обычного пользователя
        second_user = baker.make(User)
        second_booking = baker.make(Booking, client=second_user.client)
        path = f"/booking_manager/api/v1/bookings/{second_booking.id}/"
        response = self.client.get(path)
        self.assertEqual(response.status_code, 404)


    def test_check_filter(self):
        # Проверяем фильт
        second_booking = baker.make(Booking, client=self.user.client, is_active=False)
        path = "/booking_manager/api/v1/bookings/?is_active=false"
        response = self.client.get(path)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['is_active'], False)



class TestBookingReportView(TestCase):
    def setUp(self):
        # Создаем пользователя c правами сотрудника
        test_user_email = 'test@admin.com'
        test_user_password = 'test_admin'
        self.user = User.objects.create_user(email=test_user_email, password=test_user_password, is_staff=True)
        self.client.force_login(self.user)

    @patch('booking_manager.views.send_mail')
    def test_valid_report(self, mock_send_mail):
        # Проверяем отправку корректных данных
        first_test_book_name = 'test_name1'
        second_test_book_name = 'test_name2'
        third_test_book_name = 'test_name3'

        Booking.objects.create(name=first_test_book_name, is_active=True, created_at=timezone.now())
        Booking.objects.create(name=second_test_book_name, is_active=False, created_at=timezone.now())
        third_booking = Booking.objects.create(name=third_test_book_name, is_active=True)
        Booking.objects.filter(id=third_booking.id).update(created_at=timezone.now() - timedelta(days=1))

        path = "/booking_manager/bookingreport/"
        response = self.client.post(path)
        self.assertEqual(response.status_code, 200)
        mock_send_mail.assert_called_once()
        call_kwargs = mock_send_mail.call_args.kwargs
        self.assertEqual(call_kwargs['subject'], 'Daily Bookings Report')
        self.assertEqual(call_kwargs['recipient_list'], [self.user.email])
        self.assertIn('total — 2, confirmed — 1, unconfirmed — 1.', call_kwargs['message'])

    @patch('booking_manager.views.send_mail')
    def test_report_send_mail_error(self, mock_send_mail):
        # Проверяем работу системы при аварии почтового сервера
        mock_send_mail.side_effect = Exception("SMTP server is down")
        path = "/booking_manager/bookingreport/"
        response = self.client.post(path)
        self.assertEqual(response.status_code, 500)
        mock_send_mail.assert_called_once()
        self.assertEqual(response.json()['status'], 'error')
        self.assertIn('SMTP server is down', response.json()['detail'])


    @patch('booking_manager.views.send_mail')
    def test_report_check_access(self, mock_send_mail):
        # Создаем обычного пользователя
        test_user_email = 'test@test.com'
        test_user_password = 'test'
        self.user = User.objects.create_user(email=test_user_email, password=test_user_password)
        self.client.force_login(self.user)

        # Проверяем ошибку доступа
        path = "/booking_manager/bookingreport/"
        response = self.client.post(path)
        self.assertEqual(response.status_code, 403)
        mock_send_mail.assert_not_called()







