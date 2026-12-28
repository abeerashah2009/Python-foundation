import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from temperature_converter import (
    celsius_to_fahrenheit, fahrenheit_to_celsius,
    safe_celsius_to_fahrenheit
)
from advanced_converter import (
    convert_from_celsius, universal_temperature_converter
)
from batch_processor import process_temperature_list
from best_practices import temperature_converter_with_logging


class TemperatureTests(unittest.TestCase):
    def test_celsius_to_fahrenheit(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(25), 77)

    def test_fahrenheit_to_celsius(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(77), 25)

    def test_absolute_zero(self):
        self.assertIsNone(safe_celsius_to_fahrenheit(-300)[0])

    def test_invalid_input(self):
        self.assertIsNone(safe_celsius_to_fahrenheit("abc")[0])

    def test_multiple_values(self):
        f, k, r, status = convert_from_celsius(100)
        self.assertEqual(status, "Success")
        self.assertAlmostEqual(f, 212)
        self.assertAlmostEqual(k, 373.15)
        self.assertAlmostEqual(r, 671.67)

    def test_universal_converter(self):
        result, status = universal_temperature_converter(32, "F", "C")
        self.assertEqual(status, "Success")
        self.assertAlmostEqual(result, 0)

    def test_invalid_scale(self):
        result, status = universal_temperature_converter(20, "X", "C")
        self.assertIsNone(result)
        self.assertNotEqual(status, "Success")

    def test_batch_processing(self):
        result = process_temperature_list([0, 25, "bad"], "c_to_f")
        self.assertEqual(len(result), 2)
        self.assertAlmostEqual(result[1][1], 77)

    def test_logging_converter(self):
        result, success, message = temperature_converter_with_logging(25, "C", "F")
        self.assertTrue(success)
        self.assertAlmostEqual(result, 77)


if __name__ == "__main__":
    unittest.main()
