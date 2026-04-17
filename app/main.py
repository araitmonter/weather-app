import requests
from app.config import MAX_CITY_INPUT_LENGTH
from app.weather_client import get_weather_for_city
from app.formatter import format_weather_list


def parse_city_input(user_input: str) -> list[str]:
    """
    Convierte una cadena como:
    'Berlin, Madrid, Paris'
    en una lista limpia de ciudades.
    """
    cities = [city.strip() for city in user_input.split(",")]
    return [city for city in cities if city]


def is_valid_city_name(city_name: str) -> bool:
    """
    Validación básica de entrada.
    """
    if not city_name:
        return False

    if len(city_name) > MAX_CITY_INPUT_LENGTH:
        return False

    return True


def main():
    print("Consulta del clima con Open-Meteo")
    print("Puedes escribir una o varias ciudades separadas por comas.")
    print("Ejemplo: Berlin, Madrid, Paris\n")

    user_input = input("Ingresa el nombre de una o varias ciudades: ").strip()

    if not user_input:
        print("Por favor, escribe al menos una ciudad.")
        return

    city_list = parse_city_input(user_input)

    if not city_list:
        print("No se detectaron ciudades válidas.")
        return

    valid_cities = [city for city in city_list if is_valid_city_name(city)]

    if not valid_cities:
        print("Las ciudades ingresadas no son válidas.")
        return

    results = []

    for city in valid_cities:
        try:
            weather = get_weather_for_city(city)

            if weather is None:
                print(f"No se encontró información para: {city}")
                continue

            results.append(weather)

        except requests.exceptions.Timeout:
            print(f"Tiempo de espera agotado al consultar la ciudad: {city}")
        except requests.exceptions.ConnectionError:
            print(f"Error de conexión al consultar la ciudad: {city}")
        except requests.exceptions.HTTPError as e:
            print(f"Error HTTP al consultar {city}: {e}")
        except KeyError:
            print(f"La respuesta de la API para {city} no tuvo el formato esperado.")
        except Exception as e:
            print(f"Ocurrió un error inesperado con {city}: {e}")

    print(format_weather_list(results))