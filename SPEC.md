# SPEC: Student Grade Report

## What it reads
`grades.py` reads a CSV file (default `marks.csv`, or a path given as the first
command-line argument). The header is `student_id,name,quiz,midterm,assignment,final`.
Each row is one student. Marks are numbers from 0 to 100. All data is synthetic.

## What it prints
One line per student, in file order:

```
S001  Ahmed Hassan       avg  91.25  grade A
```

- **Average** = plain mean of the four marks (equal weight), shown with 2 decimals.
- The grade is decided from the exact (unrounded) average.

## Grade bands
| Average        | Grade |
|----------------|-------|
| 90 and above   | A     |
| 80 to below 90 | B     |
| 70 to below 80 | C     |
| 60 to below 70 | D     |
| below 60       | F     |

## Edge cases
1. **Empty file** (no file content, or header only): print `No student records found.`
   and exit with code 0.
2. **Missing mark** (empty cell): average the marks that are present and add
   `(N missing)` to the line. If all four are missing, print an error line for that student.
3. **Mark above 100, below 0, or not a number**: do not grade that student. Print
   `S008  Laila Samir  ERROR: invalid mark '105' in assignment` and continue with the others.

## Checks (run against `marks.csv`)
1. S001 Ahmed Hassan prints `avg 91.25 grade A`.
2. S010 Dina Khaled (exactly 80.00) prints grade **B**, not C (lower band edge is inclusive).
3. S006 Salma Mostafa (empty midterm) prints `avg 76.00 grade C (1 missing)`.
4. S008 Laila Samir (assignment = 105) prints an ERROR line and the other 9 students still print.
5. An empty file and a header-only file both print `No student records found.` and exit 0.
