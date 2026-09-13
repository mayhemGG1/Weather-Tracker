import requests
from django.conf import settings


class WeatherAPIError(Exception):
    pass


def fetch_weather(city_name: str) -> dict:
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city_name,
        'appid': settings.OPENWEATHER_API_KEY,
        'units': 'metric',
    }

    try:
        response = requests.get(url, params=params, timeout=5)
    except requests.exceptions.RequestException as e:
        raise WeatherAPIError(f"Не вдалося з'єднатися з сервісом погоди: {e}")

    if response.status_code == 404:
        raise WeatherAPIError(f"Місто '{city_name}' не знайдено.")

    if response.status_code != 200:
        raise WeatherAPIError(f"Помилка API: код {response.status_code}")

    data = response.json()

    return {
        'temperature': data['main']['temp'],
        'description': data['weather'][0]['description'],
        'humidity': data['main']['humidity'],
    }