from app.formatter import format_weather, format_weather_list


def test_format_weather():
    result = format_weather("Berlin", "Germany", 18.5)

    assert result == "Berlin, Germany: 18.5 °C"


def test_format_weather_list():
    data = [
        {"city": "Berlin", "country": "Germany", "temperature": 18.5},
        {"city": "Madrid", "country": "Spain", "temperature": 24.0},
    ]

    result = format_weather_list(data)

    assert "Berlin, Germany: 18.5 °C" in result
    assert "Madrid, Spain: 24.0 °C" in result