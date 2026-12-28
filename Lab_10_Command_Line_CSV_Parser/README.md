# Lab 10: Command-Line CSV Parser

## Objectives
- Parse CSV files using Python csv module.
- Calculate average, minimum and maximum.
- Filter records by column values.
- Build a flexible CLI using argparse.
- Handle file and input errors.

## Requirements
- Python 3.8+
- Standard Python libraries: csv, argparse, sys

## Usage

Basic statistics:
python3 csv_parser.py sample_data.csv --column salary

Filter:
python3 csv_parser.py employees.csv --column salary --filter department Engineering

Show filtered rows:
python3 csv_parser.py employees.csv --column age --filter department HR --show-data

Help:
python3 csv_parser.py --help
