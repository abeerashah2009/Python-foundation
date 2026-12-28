def read_file_basic(filename):
    with open(filename, encoding="utf-8") as file:
        return file.read()


def read_file_with_exceptions(filename):
    file = None
    try:
        print(f"Opening: {filename}")
        file = open(filename, encoding="utf-8")
        content = file.read()
        print(f"Read {len(content)} characters")
        return content
    except FileNotFoundError:
        print(f"File not found: {filename}")
    except PermissionError:
        print(f"Permission denied: {filename}")
    except OSError as error:
        print(f"I/O error: {error}")
    finally:
        if file and not file.closed:
            file.close()
            print("File closed")


if __name__ == "__main__":
    read_file_with_exceptions("file_handler.py")
    read_file_with_exceptions("missing.txt")
