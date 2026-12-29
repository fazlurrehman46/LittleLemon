from django.test import TestCase
from rest_framework.test import APIClient
from restaurant.models import Menu
from restaurant.serializers import MenuSerializer


class MenuViewTest(TestCase):

    def setUp(self):
        self.client = APIClient()

        Menu.objects.create(
            title="Greek Salad",
            price=12.50,
            inventory=20
        )

    def test_getall(self):
        response = self.client.get('/menu/')

        self.assertEqual(response.status_code, 200)

        menu_items = Menu.objects.all()
        serializer = MenuSerializer(menu_items, many=True)

        self.assertEqual(response.data, serializer.data)