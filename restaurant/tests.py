from django.test import TestCase
from rest_framework.test import APIClient
from restaurant.models import Menu, Booking


class MenuViewTest(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.menu = Menu.objects.create(
            title="Greek Salad",
            price=12.50,
            inventory=20
        )

    def test_getall(self):
        response = self.client.get('/menu/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], 'Greek Salad')


class BookingViewTest(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.booking = Booking.objects.create(
            name="John",
            no_of_guests=2,
            booking_date="2026-12-30T19:00:00Z"
        )

    def test_getall(self):
        response = self.client.get('/booking/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['name'], 'John')