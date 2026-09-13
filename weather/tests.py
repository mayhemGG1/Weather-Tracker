from unittest.mock import patch, Mock
from django.test import TestCase
from django.contrib.auth.models import User

from .models import City, WeatherRecord
from .services import fetch_weather, WeatherAPIError


class FetchWeatherTests(TestCase):

    @patch('weather.services.requests.get')
    def test_fetch_weather_success(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'main': {'temp': 20.5, 'humidity': 60},
            'weather': [{'description': 'clear sky'}],
        }
        mock_get.return_value = mock_response

        result = fetch_weather('Kyiv')

        self.assertEqual(result['temperature'], 20.5)
        self.assertEqual(result['description'], 'clear sky')
        self.assertEqual(result['humidity'], 60)

    @patch('weather.services.requests.get')
    def test_fetch_weather_city_not_found(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        with self.assertRaises(WeatherAPIError):
            fetch_weather('NotARealCity123')


class CityAccessTests(TestCase):

    def setUp(self):
        self.user1 = User.objects.create_user(username='user1', password='testpass123')
        self.user2 = User.objects.create_user(username='user2', password='testpass123')
        self.city = City.objects.create(user=self.user1, name='Kyiv')

    def test_owner_can_view_city(self):
        self.client.login(username='user1', password='testpass123')
        response = self.client.get(f'/city/{self.city.id}/')
        self.assertEqual(response.status_code, 200)

    def test_other_user_cannot_view_city(self):
        self.client.login(username='user2', password='testpass123')
        response = self.client.get(f'/city/{self.city.id}/')
        self.assertEqual(response.status_code, 404)

    def test_anonymous_user_redirected_to_login(self):
        response = self.client.get(f'/city/{self.city.id}/')
        self.assertEqual(response.status_code, 302)