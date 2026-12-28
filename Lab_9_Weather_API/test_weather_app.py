import unittest
from unittest.mock import patch, Mock
import weather_app_final as app

SAMPLE = {
    "name": "London", "sys": {"country": "GB"},
    "main": {"temp": 20, "feels_like": 19, "humidity": 55, "pressure": 1012},
    "weather": [{"description": "clear sky"}],
    "wind": {"speed": 3.5}, "visibility": 10000
}

class TestWeather(unittest.TestCase):
    def test_valid_city(self):
        self.assertTrue(app.validate_city_name("New York"))

    def test_invalid_city(self):
        self.assertFalse(app.validate_city_name("London123"))
        self.assertFalse(app.validate_city_name(""))

    def test_extract(self):
        self.assertEqual(app.extract_weather_info(SAMPLE)["City"], "London")

    def test_missing_data(self):
        self.assertIsNone(app.extract_weather_info(None))

    def test_temperature(self):
        self.assertEqual(app.convert_temperature(0)["Fahrenheit"], "32.0°F")

    @patch("weather_app_final.requests.get")
    def test_api_success(self, mock_get):
        response = Mock(status_code=200)
        response.json.return_value = SAMPLE
        mock_get.return_value = response
        self.assertEqual(app.get_weather_data("London", "test"), SAMPLE)

    @patch("weather_app_final.requests.get")
    def test_api_404(self, mock_get):
        mock_get.return_value = Mock(status_code=404)
        self.assertIsNone(app.get_weather_data("London", "test"))

if __name__ == "__main__":
    unittest.main()
