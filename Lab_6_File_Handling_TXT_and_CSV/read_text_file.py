from pathlib import Path


def read_students(filename="students.txt"):
    students = []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()

                if not line:
                    continue

                parts = line.split(" - ")

                if len(parts) != 3:
                    print(f"Skipping invalid line {line_number}")
                    continue

                name, subject, grade_text = parts
                grade = grade_text.replace("Grade:", "").strip()

                students.append({
                    "name": name.strip(),
                    "subject": subject.strip(),
                    "grade": grade
                })

    except FileNotFoundError:
        print(f"File not found: {filename}")

    return students


if __name__ == "__main__":
    for student in read_students():
        print(student)
