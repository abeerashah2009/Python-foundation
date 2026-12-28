import csv
from pathlib import Path


def verify_text_file(filename):
    path = Path(filename)

    if not path.is_file():
        print(f"FAIL: {filename} missing")
        return False

    with path.open(encoding="utf-8") as file:
        rows = [line.strip() for line in file if line.strip()]

    print(f"PASS: {filename} ({len(rows)} records)")
    return bool(rows)


def verify_csv_file(filename, expected_rows=None):
    path = Path(filename)

    if not path.is_file():
        print(f"FAIL: {filename} missing")
        return False

    try:
        with path.open(newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            rows = list(reader)

        valid = bool(reader.fieldnames) and all(
            None not in row and all(value is not None for value in row.values())
            for row in rows
        )

        if expected_rows is not None:
            valid = valid and len(rows) == expected_rows

        print(
            f"{'PASS' if valid else 'FAIL'}: "
            f"{filename} ({len(rows)} records)"
        )
        return valid

    except (OSError, csv.Error):
        print(f"FAIL: {filename} could not be read")
        return False


if __name__ == "__main__":
    results = [
        verify_text_file("students.txt"),
        verify_csv_file("sales_data.csv", 10),
        verify_csv_file("sales_summary.csv", 14),
        verify_csv_file("detailed_sales_report.csv", 10)
    ]

    print(f"\nVerification: {sum(results)}/{len(results)} passed")
    raise SystemExit(0 if all(results) else 1)
