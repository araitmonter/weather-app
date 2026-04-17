import requests
from app.config import (
    GEOCODING_BASE_URL,
    WEATHER_BASE_URL,
    DEFAULT_LANGUAGE,
    DEFAULT_TEMPERATURE_UNIT,
    REQUEST_TIMEOUT,
)


def get_coordinates(city_name: str) -> dict | None:
    """
    Busca una ciudad en la API de geocodificación de Open-Meteo
    y devuelve sus coordenadas principales.
    """
    params = {
        "name": city_name,
        "count": 1,
        "language": DEFAULT_LANGUAGE,
        "format": "json",
    }

    response = requests.get(
        GEOCODING_BASE_URL,
        params=params,
        timeout=REQUEST_TIMEOUT
    )
    response.raise_for_status()
    data = response.json()

    results = data.get("results")
    if not results:
        return None

    place = results[0]
    return {
        "name": place.get("name", city_name),
        "country": place.get("country", "Desconocido"),
        "latitude": place.get("latitude"),
        "longitude": place.get("longitude"),
    }


def get_current_temperature(latitude: float, longitude: float) -> float:
    """
    Consulta la temperatura actual usando latitud y longitud.
    """
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m",
        "temperature_unit": DEFAULT_TEMPERATURE_UNIT,
    }

    response = requests.get(
        WEATHER_BASE_URL,
        params=params,
        timeout=REQUEST_TIMEOUT
    )
    response.raise_for_status()
    data = response.json()

    return data["current"]["temperature_2m"]


def get_weather_for_city(city_name: str) -> dict | None:
    """
    Flujo completo:
    1. Buscar coordenadas de la ciudad.
    2. Obtener temperatura actual.
    3. Regresar un diccionario con la información.
    """
    location = get_coordinates(city_name)

    if location is None:
        return None

    temperature = get_current_temperature(
        location["latitude"],
        location["longitude"]
    )

    return {
        "city": location["name"],
        "country": location["country"],
        "temperature": temperature,
    }