import random

from django.test import Client, TransactionTestCase
from account.models import User
from booking_manager.models import Booking
from django.utils import timezone
from datetime import timedelta
from django.shortcuts import reverse

class TestBookingListView(TransactionTestCase):
    def setUp(self):
        test_user_email = 'test@test.com'
        test_user_password = 'test'
        self.user = User.objects.create_superuser(email=test_user_email, password= test_user_password)
        self.client = Client()
        self.client.force_login(self.user)
        self.url = '/booking_manager/bookings/'

    def test_zero_book_list_view(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        result = response.context.get('bookings')
        self.assertEqual(len(result), 0)

    def test_many_book_list_view(self):
        test_book_count = 5
        future_time = timezone.now() + timedelta(days=1)
        for name in range(test_book_count):
            test_name = f'name {name}'
            Booking.objects.create(name=test_name, is_active=True, visit_time=future_time)

        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        result = response.context.get('bookings')
        self.assertEqual(len(result), test_book_count)
        first_test_name_in_queryset = f'name {test_book_count - 1}'
        self.assertEqual(result[0].name, first_test_name_in_queryset)
        # import pdb;pdb.set_trace()
        # self.assertFalse(result[0].is_active__isnull==False)