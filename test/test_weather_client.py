from unittest.mock import Mock, patch
from app.weather_client import get_coordinates, get_current_temperature


@patch("app.weather_client.requests.get")
def test_get_coordinates_success(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {
        "results": [
            {
                "name": "Berlin",
                "country": "Germany",
                "latitude": 52.52,
                "longitude": 13.41
            }
        ]
    }
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = get_coordinates("Berlin")

    assert result["name"] == "Berlin"
    assert result["country"] == "Germany"
    assert result["latitude"] == 52.52
    assert result["longitude"] == 13.41


@patch("app.weather_client.requests.get")
def test_get_current_temperature_success(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {
        "current": {
            "temperature_2m": 21.7
        }
    }
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = get_current_temperature(52.52, 13.41)

    assert result == 21.7