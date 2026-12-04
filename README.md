# Week 4 Lab: Student Grade Report

A small Python script, built with an AI coding agent from [SPEC.md](SPEC.md), that reads
a CSV of student marks and prints each student's average and letter grade.
All data in `marks.csv` is synthetic (made-up students).

## Requirements
Python 3.10 or newer (written for 3.11). Standard library only: nothing to install.

## How to run
```
python grades.py marks.csv
```
If no path is given, it reads `marks.csv` in the current folder.

## Sample output
```
S001  Ahmed Hassan       avg  91.25  grade A
S006  Salma Mostafa      avg  76.00  grade C  (1 missing)
S008  Laila Samir        ERROR: invalid mark '105' in assignment
```

## Files
| File | What it is |
|------|------------|
| `SPEC.md` | What the script must do: output, grade bands, edge cases, checks |
| `CLAUDE.md` | Rules file for the AI agent (Claude Code) |
| `marks.csv` | Synthetic data, 10 students, with one missing mark and one mark above 100 |
| `grades.py` | The script |
| `REVIEW.md` | Problems and doubts found in the generated code |
