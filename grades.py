"""Read a CSV of student marks and print each student's average and letter grade."""
import csv
import sys

MARK_COLUMNS = ["quiz", "midterm", "assignment", "final"]


def read_rows(path):
    # utf-8-sig strips the BOM that Excel adds, otherwise the first header is '﻿student_id'.
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def parse_marks(row):
    """Return (marks, missing_count). Raise ValueError for an invalid mark."""
    marks, missing = [], 0
    for col in MARK_COLUMNS:
        if row.get(col) is None:  # DictReader gives None when a row has too few cells
            raise ValueError(f"row is too short, no '{col}' column")
        raw = row[col].strip()
        if raw == "":
            missing += 1
            continue
        try:
            value = float(raw)
        except ValueError:
            raise ValueError(f"invalid mark '{raw}' in {col}") from None
        if not 0 <= value <= 100:
            raise ValueError(f"invalid mark '{raw}' in {col}")
        marks.append(value)
    if not marks:
        raise ValueError("all marks are missing")
    return marks, missing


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
    rows = read_rows(path)
    if not rows:
        print("No student records found.")
        return
    for row in rows:
        label = f"{row['student_id']}  {row['name']:<17}"
        try:
            marks, missing = parse_marks(row)
        except ValueError as err:
            print(f"{label}  ERROR: {err}")
            continue
        avg = average(marks)
        note = f"  ({missing} missing)" if missing else ""
        print(f"{label}  avg {avg:6.2f}  grade {letter_grade(avg)}{note}")


if __name__ == "__main__":
    main()
