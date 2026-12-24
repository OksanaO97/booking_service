from model_bakery import baker
from rest_framework.test import APIClient, APITransactionTestCase
from account.models import User
from booking_manager.models import Booking




class TestBookViewSet(APITransactionTestCase):
    def setUp(self):
        self.user = baker.make(User)
        self.client = APIClient()
        self.client.force_authenticate(self.user)
        self.booking = baker.make(Booking, client=self.user.client)

    def test_success_list_book(self):
        path = "/booking_manager/api/v1/bookings/"
        response = self.client.get(path)
        import pdb; pdb.set_trace()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data['results']), 1)