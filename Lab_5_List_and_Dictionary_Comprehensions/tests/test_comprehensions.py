import unittest

from even_extractor import demonstrate_even_extraction
from dict_comprehension import (
    basic_dictionary_creation,
    conditional_dictionary_creation,
    advanced_dictionary_techniques,
)
from conditional_comprehensions import (
    filtering_comprehensions,
    conditional_expressions,
    advanced_conditional_patterns,
)
from comprehensive_practice import data_analysis_scenario


class ComprehensionTests(unittest.TestCase):
    def test_even_extraction(self):
        basic, ranged, squared = demonstrate_even_extraction()
        self.assertEqual(basic, [2, 4, 6, 8, 10])
        self.assertEqual(ranged, [2, 4, 6, 8, 10, 12, 14, 16, 18, 20])
        self.assertEqual(squared, [4, 16, 36, 64, 100])

    def test_dictionary_creation(self):
        grades, products = basic_dictionary_creation()
        self.assertEqual(grades["Alice"], 85)
        self.assertEqual(products["Mouse"], 25.50)

    def test_conditional_dictionary(self):
        cities, categories = conditional_dictionary_creation()
        self.assertIn("New York", cities)
        self.assertEqual(categories["New York"], "Mega City")

    def test_advanced_dictionary(self):
        indexes, words, grades = advanced_dictionary_techniques()
        self.assertEqual(indexes["apple"], 0)
        self.assertEqual(words["hello"]["vowel_count"], 2)
        self.assertIn("Math", grades["Alice"])

    def test_filtering(self):
        high, cs, special = filtering_comprehensions()
        self.assertIn("Alice", high)
        self.assertEqual(cs, ["Alice", "Diana"])
        self.assertIn("Bob", special)

    def test_conditional_expressions(self):
        descriptions, categories, status = conditional_expressions()
        self.assertEqual(len(descriptions), 10)
        self.assertEqual(categories[32], "Freezing")
        self.assertEqual(status[85], "Safe")

    def test_advanced_conditions(self):
        available, status, categories = advanced_conditional_patterns()
        self.assertIn("Monitor", available)
        self.assertEqual(status["Headphones"], "RESTOCK")
        self.assertIn("Book", categories["Education"])

    def test_sales_analysis(self):
        high, performance, monthly = data_analysis_scenario()
        self.assertTrue(high)
        self.assertIn("Alice", performance)
        self.assertIn("January", monthly)


if __name__ == "__main__":
    unittest.main()
