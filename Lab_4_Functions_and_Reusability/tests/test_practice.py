import unittest
from practice_exercises import (
    temperature_statistics,
    validate_temperature_range,
)


class PracticeExerciseTests(unittest.TestCase):
    def test_temperature_statistics(self):
        result = temperature_statistics([10, 20, 30])
        self.assertEqual(result["minimum"], 10)
        self.assertEqual(result["maximum"], 30)
        self.assertEqual(result["average"], 20)
        self.assertEqual(result["count"], 3)

    def test_empty_statistics(self):
        with self.assertRaises(ValueError):
            temperature_statistics([])

    def test_safe_temperature(self):
        self.assertTrue(validate_temperature_range(25, 0, 40)[0])

    def test_unsafe_temperature(self):
        self.assertFalse(validate_temperature_range(50, 0, 40)[0])

    def test_invalid_range(self):
        self.assertFalse(validate_temperature_range(20, 40, 0)[0])

    def test_invalid_input(self):
        self.assertFalse(validate_temperature_range("bad", 0, 40)[0])


if __name__ == "__main__":
    unittest.main()
