import json
import tempfile
import unittest
from pathlib import Path

from file_handler import read_file_with_exceptions
from enhanced_file_handler import read_file_with_context_manager, write_file_safely
from json_handler import read_json_file, write_json_file, validate_json_structure
from advanced_json_handler import JSONProcessor, JSONFileError
from advanced_logging import DataProcessor


class TestLab8(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)
        self.json_file = self.folder / "data.json"
        self.json_file.write_text('{"name": "Abeera", "age": 20}', encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_file_read_and_missing(self):
        self.assertIn("Abeera", read_file_with_context_manager(str(self.json_file)))
        self.assertIsNone(read_file_with_exceptions(str(self.folder / "missing.txt")))

    def test_safe_write(self):
        target = self.folder / "output.txt"
        self.assertTrue(write_file_safely(str(target), "hello"))
        self.assertEqual(target.read_text(), "hello")

    def test_json_read_write_validate(self):
        self.assertEqual(read_json_file(str(self.json_file))["name"], "Abeera")
        self.assertTrue(validate_json_structure({"name": "A"}, ["name"]))
        self.assertFalse(validate_json_structure({}, ["name"]))
        target = self.folder / "new.json"
        self.assertTrue(write_json_file(str(target), {"ok": True}))

    def test_invalid_json(self):
        bad = self.folder / "bad.json"
        bad.write_text("{invalid", encoding="utf-8")
        self.assertIsNone(read_json_file(str(bad)))

    def test_custom_json_processor(self):
        processor = JSONProcessor()
        schema = {"required_fields": ["name"], "field_types": {"age": int}}
        self.assertEqual(processor.load_json_with_validation(str(self.json_file), schema)["name"], "Abeera")
        with self.assertRaises(JSONFileError):
            processor.load_json_with_validation(str(self.folder / "missing.json"), schema)
        self.assertEqual(processor.get_processing_summary()["successful"], 1)

    def test_logging_processor(self):
        processor = DataProcessor()
        self.assertEqual(processor.process_json_file(str(self.json_file))["name"], "Abeera")
        self.assertEqual(processor.get_statistics()["processed"], 1)


if __name__ == "__main__":
    unittest.main()
