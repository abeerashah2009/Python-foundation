from read_text_file import read_students

GRADE_POINTS = {
    "A+": 4.0, "A": 4.0, "A-": 3.7,
    "B+": 3.3, "B": 3.0, "B-": 2.7,
    "C+": 2.3, "C": 2.0, "C-": 1.7,
    "D": 1.0, "F": 0.0
}


def calculate_student_statistics(filename="students.txt"):
    students = read_students(filename)

    if not students:
        return {}

    subject_counts = {}
    grade_counts = {}

    for student in students:
        subject = student["subject"]
        grade = student["grade"]

        subject_counts[subject] = subject_counts.get(subject, 0) + 1
        grade_counts[grade] = grade_counts.get(grade, 0) + 1

    grade_values = [
        GRADE_POINTS[s["grade"]]
        for s in students if s["grade"] in GRADE_POINTS
    ]

    return {
        "total_students": len(students),
        "subject_counts": subject_counts,
        "grade_counts": grade_counts,
        "average_grade_points": (
            sum(grade_values) / len(grade_values) if grade_values else 0
        )
    }


if __name__ == "__main__":
    print(calculate_student_statistics())
