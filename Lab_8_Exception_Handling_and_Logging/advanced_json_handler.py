import json
from datetime import datetime


class JSONFileError(Exception):
    pass


class JSONValidationError(JSONFileError):
    pass


class JSONStructureError(JSONFileError):
    pass


class JSONProcessor:
    def __init__(self):
        self.processed_files = []

    def load_json_with_validation(self, filename, schema=None):
        try:
            with open(filename, encoding="utf-8") as file:
                data = json.load(file)

            if schema:
                if not isinstance(data, dict):
                    raise JSONStructureError("Expected a JSON object")
                for field in schema.get("required_fields", []):
                    if field not in data:
                        raise JSONValidationError(f"Missing field: {field}")
                for field, expected in schema.get("field_types", {}).items():
                    if field in data and not isinstance(data[field], expected):
                        raise JSONValidationError(f"Invalid type for {field}")

            self.processed_files.append({"filename": filename, "status": "success",
                                         "timestamp": datetime.now().isoformat()})
            return data
        except (OSError, json.JSONDecodeError, JSONValidationError, JSONStructureError) as error:
            self.processed_files.append({"filename": filename, "status": "error",
                                         "message": str(error)})
            if isinstance(error, JSONFileError):
                raise
            raise JSONFileError(str(error)) from error

    def get_processing_summary(self):
        success = sum(item["status"] == "success" for item in self.processed_files)
        return {"total_processed": len(self.processed_files),
                "successful": success, "failed": len(self.processed_files) - success,
                "details": self.processed_files}


if __name__ == "__main__":
    processor = JSONProcessor()
    with open("valid_user.json", "w", encoding="utf-8") as file:
        json.dump({"id": 1, "name": "Alice", "email": "alice@example.com", "age": 28}, file)
    schema = {"required_fields": ["id", "name", "email"],
              "field_types": {"id": int, "name": str, "email": str}}
    for filename in ["valid_user.json", "missing_user.json"]:
        try:
            print(processor.load_json_with_validation(filename, schema))
        except JSONFileError as error:
            print(f"Processing error: {error}")
    print(processor.get_processing_summary())
