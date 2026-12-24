from unittest.mock import patch
from django.test import Client, TransactionTestCase
from account.models import User, Barber, Client as ClientProfile
from booking_manager.models import Booking, BookingService, Barbershop
from django.utils import timezone
from datetime import timedelta
from booking_manager.utils import SomeData





# with patch.object(SomeData, "get_some_data",  return_value= ['count 1']) as mock_method:
#     SomeData().get_some_data()





class TestBookingCreateView(TransactionTestCase):
    def setUp(self):
        # Создаем пользователя
        test_user_email = 'test@test.com'
        test_user_password = 'test'
        self.user = User.objects.create_user(email=test_user_email, password= test_user_password)
        self.client_profile = self.user.client

        # Создаем барбера
        test_user2_email = 'test2@test.com'
        test_user2_password = 'test2'
        self.user2 = User.objects.create_user(email=test_user2_email, password=test_user2_password)
        self.barbershop = Barbershop.objects.create(name= 'Brills', address='Minsk')
        self.barber = Barber.objects.create(user=self.user2, barbershop=self.barbershop)

        # Создаем услугу
        self.service = BookingService.objects.create(name='Стрижка', price=50, duration_minute=30)

        self.client = Client()
        self.client.force_login(self.user)
        self.url = '/booking_manager/newbooking/'

    @patch('booking_manager.views.send_confirm.delay')
    def test_create_book_list_view(self,  mock_send_confirm):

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
        response = self.client.post(self.url, data=data)
        self.assertEqual(response.status_code, 302)
        bookings = Booking.objects.all()
        # import pdb; pdb.set_trace()
        self.assertEqual(bookings.count(), 1)
        self.assertEqual(bookings[0].name, test_book_name)
        self.assertEqual(bookings[0].booking_service, self.service)
        self.assertEqual(bookings[0].barber, self.barber)
        mock_send_confirm.assert_called_once()
