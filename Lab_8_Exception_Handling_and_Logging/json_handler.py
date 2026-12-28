import json


def read_json_file(filename):
    try:
        with open(filename, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"File not found: {filename}")
    except json.JSONDecodeError as error:
        print(f"Invalid JSON at line {error.lineno}, column {error.colno}")
    except (PermissionError, OSError) as error:
        print(f"File error: {error}")
    return None


def write_json_file(filename, data):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)
        return True
    except (TypeError, OSError) as error:
        print(f"JSON write error: {error}")
        return False


def validate_json_structure(data, required_fields):
    if not isinstance(data, dict):
        print("JSON must contain an object")
        return False
    missing = [field for field in required_fields if field not in data]
    if missing:
        print(f"Missing fields: {missing}")
        return False
    return True


if __name__ == "__main__":
    write_json_file("valid_data.json", {"name": "John", "age": 30, "email": "john@example.com"})
    with open("malformed_data.json", "w", encoding="utf-8") as file:
        file.write('{"name": "Jane", "age": }')
    print(read_json_file("valid_data.json"))
    print("Validation:", validate_json_structure(read_json_file("valid_data.json"), ["name", "age", "email"]))
    read_json_file("malformed_data.json")
    read_json_file("missing.json")
