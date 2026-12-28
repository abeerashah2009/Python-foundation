#!/usr/bin/env python3
"""
CSV Parser - Command-line CSV analysis tool.
"""

import csv
import argparse
import sys
from typing import List, Dict, Any


def read_csv_file(filename: str) -> List[Dict[str, Any]]:
    try:
        with open(filename, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            if not reader.fieldnames:
                raise ValueError("CSV file has no headers.")
            if len(set(reader.fieldnames)) != len(reader.fieldnames):
                raise ValueError("CSV contains duplicate column names.")
            return list(reader)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)
    except (OSError, csv.Error, ValueError) as error:
        print(f"Error reading file: {error}")
        sys.exit(1)


def is_numeric(value: str) -> bool:
    try:
        float(value)
        return True
    except (ValueError, TypeError):
        return False


def convert_to_number(value: str) -> float:
    try:
        return float(value)
    except (ValueError, TypeError):
        return 0.0


def calculate_statistics(data: List[Dict[str, Any]], column: str) -> Dict[str, float]:
    if not data:
        return {"avg": 0, "min": 0, "max": 0, "count": 0}

    if column not in data[0]:
        print(f"Error: Column '{column}' not found.")
        print(f"Available columns: {', '.join(data[0].keys())}")
        sys.exit(1)

    values = []
    for row in data:
        value = row[column].strip()
        if is_numeric(value):
            values.append(convert_to_number(value))
        else:
            print(f"Warning: Skipping non-numeric value '{value}'.")

    if not values:
        print(f"Error: No numerical values found in '{column}'.")
        sys.exit(1)

    return {
        "avg": round(sum(values) / len(values), 2),
        "min": min(values),
        "max": max(values),
        "count": len(values)
    }


def display_statistics(stats: Dict[str, float], column: str) -> None:
    print(f"\nStatistics for column '{column}':")
    print("-" * 40)
    print(f"Average: {stats['avg']}")
    print(f"Minimum: {stats['min']}")
    print(f"Maximum: {stats['max']}")
    print(f"Count: {stats['count']} values")


def filter_rows(data: List[Dict[str, Any]], filter_column: str,
                filter_value: str) -> List[Dict[str, Any]]:
    if not data:
        return []

    if filter_column not in data[0]:
        print(f"Error: Filter column '{filter_column}' not found.")
        print(f"Available columns: {', '.join(data[0].keys())}")
        sys.exit(1)

    return [
        row for row in data
        if row[filter_column].strip().lower() == filter_value.strip().lower()
    ]


def display_filtered_data(data: List[Dict[str, Any]],
                          filter_column: str, filter_value: str) -> None:
    if not data:
        print(f"No rows found where {filter_column} = '{filter_value}'")
        return

    headers = list(data[0].keys())
    print(f"\nFiltered rows ({len(data)} found):")
    print(" | ".join(f"{header:18}" for header in headers))
    print("-" * (21 * len(headers)))

    for row in data:
        print(" | ".join(f"{str(row[h]):18}" for h in headers))


def create_argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="CSV Parser - Analyze CSV files from command line",
        epilog="Example: python3 csv_parser.py employees.csv --column salary"
    )
    parser.add_argument("filename", help="CSV file path")
    parser.add_argument("--column", "-c", required=True,
                        help="Numerical column for statistics")
    parser.add_argument("--filter", "-f", nargs=2,
                        metavar=("COLUMN", "VALUE"),
                        help="Filter rows by column and value")
    parser.add_argument("--show-data", "-s", action="store_true",
                        help="Display filtered rows")
    return parser


def main() -> None:
    args = create_argument_parser().parse_args()

    print(f"Reading CSV file: {args.filename}")
    data = read_csv_file(args.filename)

    if not data:
        print("Error: CSV file is empty.")
        sys.exit(1)

    print(f"Successfully loaded {len(data)} rows.")

    if args.filter:
        filter_column, filter_value = args.filter
        print(f"Applying filter: {filter_column} = '{filter_value}'")
        data = filter_rows(data, filter_column, filter_value)

        if args.show_data:
            display_filtered_data(data, filter_column, filter_value)

        if not data:
            print("No data remaining after filtering.")
            sys.exit(1)

    stats = calculate_statistics(data, args.column)
    display_statistics(stats, args.column)

    if args.filter:
        print(f"\nSummary: Analyzed {stats['count']} values "
              f"where {args.filter[0]} = '{args.filter[1]}'")
    else:
        print(f"\nSummary: Analyzed {stats['count']} values "
              f"across all {len(data)} rows")


if __name__ == "__main__":
    main()
