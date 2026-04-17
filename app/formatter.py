def format_weather(city: str, country: str, temperature: float) -> str:
    """
    Devuelve una línea amigable con la información del clima.
    """
    return f"{city}, {country}: {temperature} °C"


def format_weather_list(results: list[dict]) -> str:
    """
    Formatea una lista de resultados meteorológicos.
    """
    if not results:
        return "No hay resultados para mostrar."

    lines = ["\nClima actual de las ciudades consultadas:"]
    for item in results:
        lines.append(
            f"- {item['city']}, {item['country']}: {item['temperature']} °C"
        )
    return "\n".join(lines) 