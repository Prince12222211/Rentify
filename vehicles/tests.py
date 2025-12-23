from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Vehicle
from bookings.models import Booking
import datetime


class BookingFlowTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.owner = User.objects.create_user('owner_test', 'owner@test.com', 'Owner@123')
        self.customer = User.objects.create_user('cust_test', 'cust@test.com', 'Customer@123')
        self.vehicle = Vehicle.objects.create(owner=self.owner, make='Honda', model='Civic', year=2021, price_per_day=30.00)

    def test_anonymous_post_redirects_to_login(self):
        url = reverse('vehicles:detail', args=[self.vehicle.id])
        start = (datetime.date.today() + datetime.timedelta(days=1)).isoformat()
        end = (datetime.date.today() + datetime.timedelta(days=2)).isoformat()
        resp = self.client.post(url, {'start_date': start, 'end_date': end})
        # anonymous should be redirected to login
        self.assertEqual(resp.status_code, 302)
        self.assertIn('/accounts/login/', resp['Location'])

    def test_authenticated_post_creates_booking(self):
        login = self.client.login(username='cust_test', password='Customer@123')
        self.assertTrue(login)
        url = reverse('vehicles:detail', args=[self.vehicle.id])
        start = (datetime.date.today() + datetime.timedelta(days=3)).isoformat()
        end = (datetime.date.today() + datetime.timedelta(days=4)).isoformat()
        resp = self.client.post(url, {'start_date': start, 'end_date': end})
        # after booking, we redirect to success page
        self.assertEqual(resp.status_code, 302)
        # booking should exist
        b = Booking.objects.filter(user__username='cust_test', vehicle=self.vehicle).first()
        self.assertIsNotNone(b)
        self.assertEqual(b.total_price, self.vehicle.price_per_day * ((b.end_date - b.start_date).days + 1))
from django.test import TestCase

# Create your tests here.
