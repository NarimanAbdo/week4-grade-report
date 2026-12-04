"""Read a CSV of student marks and print each student's average."""
import csv
import sys

MARK_COLUMNS = ["quiz", "midterm", "assignment", "final"]


def read_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def average(marks):
    return sum(marks) / len(marks)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "marks.csv"
    for row in read_rows(path):
        marks = [float(row[col]) for col in MARK_COLUMNS]
        print(f"{row['student_id']}  {row['name']:<17}  avg {average(marks):6.2f}")


if __name__ == "__main__":
    main()
