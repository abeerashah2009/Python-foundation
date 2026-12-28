def read_file_with_context_manager(filename):
    try:
        with open(filename, encoding="utf-8") as file:
            content = file.read()
            print(f"Read {len(content)} characters")
            return content
    except (FileNotFoundError, PermissionError, UnicodeDecodeError, OSError) as error:
        print(f"Read error: {error}")
        return None


def write_file_safely(filename, content):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(content)
        print(f"Wrote {len(content)} characters")
        return True
    except (PermissionError, OSError) as error:
        print(f"Write error: {error}")
        return False


if __name__ == "__main__":
    write_file_safely("test_data.txt", "Sample file\nSecond line")
    write_file_safely("special_chars.txt", "áéíóú ñ ¿¡")
    read_file_with_context_manager("test_data.txt")
    read_file_with_context_manager("missing_file.txt")
    read_file_with_context_manager("special_chars.txt")
