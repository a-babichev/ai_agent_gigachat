import requests
from langchain.tools import tool


def wind_direction_to_ru(deg: float) -> str:
    """Переводит направление ветра в русскоязычный формат"""
    directions = [
        'север',
        'северо-восток',
        'восток',
        'юго-восток',
        'юг',
        'юго-запад',
        'запад',
        'северо-запад'
    ]

    deg = deg % 360

    idx = int((deg + 22.5) // 45) % 8

    return directions[idx]


@tool
def get_weather(city: str) -> dict:
    """
    Получает погоду через Open-Meteo (production-safe).
    Возвращает structured dict (НЕ текст).
    """

    GEOCODE_URL = 'https://geocoding-api.open-meteo.com/v1/search'
    WEATHER_URL = 'https://api.open-meteo.com/v1/forecast'

    geo_resp = requests.get(GEOCODE_URL, params={
        'name': city,
        'count': 1,
        'language': 'ru'
    }, timeout=10)

    geo_data = geo_resp.json()

    if not geo_data.get('results'):
        return {
            'error': f'Город "{city}" не найден'
        }

    loc = geo_data['results'][0]

    lat = loc['latitude']
    lon = loc['longitude']
    name = loc['name']
    country = loc.get('country', '')

    weather_resp = requests.get(WEATHER_URL, params={
        'latitude': lat,
        'longitude': lon,
        'current_weather': True,
        'timezone': 'auto'
    }, timeout=10)

    data = weather_resp.json()
    current = data.get('current_weather', {})

    return {
        'city': name,
        'country': country,
        'temp': current.get('temperature'),
        'wind': current.get('windspeed'),
        'wind_direction': wind_direction_to_ru(
            current.get('winddirection', 0)
        ),
        'weather_code': current.get('weathercode')
    }
