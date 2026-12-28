# Lab 6: File Handling with TXT and CSV

## Objectives
- Read TXT files line by line.
- Parse student names, subjects and grades.
- Calculate student and grade statistics.
- Read CSV files using csv.DictReader.
- Calculate sales statistics.
- Generate summary and detailed CSV reports.
- Verify output files and handle errors.

## Project Files
- students.txt
- sales_data.csv
- read_text_file.py
- process_text_file.py
- read_csv_file.py
- calculate_statistics.py
- create_summary_report.py
- verify_output.py
- tests/test_file_handling.py

## How to Run
1. Run read_text_file.py
2. Run process_text_file.py
3. Run read_csv_file.py
4. Run calculate_statistics.py
5. Run create_summary_report.py
6. Run verify_output.py
7. Run unit tests:
   python3 -m unittest discover -s tests -v

## Results
- Students processed: 6
- Sales transactions: 10
- Total sales: $6,962.22
- Total quantity: 36
- Average transaction: $696.22
- Average grade points: 3.55 / 4.0
- Output verification: 4/4 passed
- Unit tests: 5/5 passed

## Error Handling
- Handles missing files.
- Validates CSV columns.
- Skips invalid sales rows.
- Uses UTF-8 encoding.
- Uses safe CSV file handling.
