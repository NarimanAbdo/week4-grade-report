"""Read a CSV of student marks and print each student's average and letter grade."""
import csv
import sys

MARK_COLUMNS = ["quiz", "midterm", "assignment", "final"]


def read_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def average(marks):
    return sum(marks) / len(marks)


# (lower bound, letter), checked from the top band down; lower bound is inclusive.
GRADE_BANDS = [(90, "A"), (80, "B"), (70, "C"), (60, "D")]


def letter_grade(avg):
    for lower, letter in GRADE_BANDS:
        if avg >= lower:
            return letter
    return "F"


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "marks.csv"
    for row in read_rows(path):
        marks = [float(row[col]) for col in MARK_COLUMNS]
        avg = average(marks)
        print(f"{row['student_id']}  {row['name']:<17}  avg {avg:6.2f}  grade {letter_grade(avg)}")


if __name__ == "__main__":
    main()
