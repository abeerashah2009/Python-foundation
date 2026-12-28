import csv
import os
import tempfile
import unittest
from pathlib import Path

from read_text_file import read_students
from process_text_file import calculate_student_statistics
from read_csv_file import read_sales_data
from calculate_statistics import calculate_sales_statistics
from create_summary_report import create_reports
from verify_output import verify_csv_file, verify_text_file


class TestFileHandling(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.old_dir = os.getcwd()
        os.chdir(self.temp.name)

    def tearDown(self):
        os.chdir(self.old_dir)
        self.temp.cleanup()

    def create_inputs(self):
        Path("students.txt").write_text(
            "John Smith - Computer Science - Grade: A\n"
            "Sarah Johnson - Mathematics - Grade: B+\n",
            encoding="utf-8"
        )

        with open("sales_data.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Date", "Product", "Category",
                "Quantity", "Price", "Sales_Rep"
            ])
            writer.writerow([
                "2024-01-15", "Laptop", "Electronics", 2, 100, "John"
            ])
            writer.writerow([
                "2024-01-16", "Mouse", "Electronics", 3, 10, "Sarah"
            ])

    def test_read_students(self):
        self.create_inputs()
        students = read_students()
        self.assertEqual(len(students), 2)
        self.assertEqual(students[0]["grade"], "A")

    def test_student_statistics(self):
        self.create_inputs()
        stats = calculate_student_statistics()
        self.assertEqual(stats["total_students"], 2)
        self.assertEqual(stats["grade_counts"]["A"], 1)

    def test_sales_statistics(self):
        self.create_inputs()
        stats = calculate_sales_statistics()
        self.assertEqual(stats["total_records"], 2)
        self.assertEqual(stats["total_sales"], 230.00)
        self.assertEqual(stats["total_quantity"], 5)

    def test_reports_and_verification(self):
        self.create_inputs()
        self.assertTrue(create_reports())
        self.assertTrue(verify_text_file("students.txt"))
        self.assertTrue(verify_csv_file("sales_data.csv", 2))
        self.assertTrue(verify_csv_file("sales_summary.csv", 4))
        self.assertTrue(verify_csv_file("detailed_sales_report.csv", 2))

    def test_missing_file(self):
        self.assertEqual(read_students("missing.txt"), [])
        self.assertEqual(read_sales_data("missing.csv"), [])


if __name__ == "__main__":
    unittest.main()
