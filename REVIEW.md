# REVIEW: problems and doubts in the generated code

The agent built `grades.py` in three steps (commits 2 to 4). It passed all five checks in
SPEC.md on `marks.csv`. I then fed it inputs the spec did not mention, and found the
issues below.

## 1. Crash on a CSV saved from Excel (wrong result: crash)
- **What:** The script opened the file with `encoding="utf-8"`. When Excel saves
  "CSV UTF-8", it puts an invisible BOM (`﻿`) at the start of the file. The first
  header then becomes `﻿student_id`, and the script stopped with
  `KeyError: 'student_id'`.
- **Why it matters:** Teachers usually edit marks in Excel. The script would fail on the
  first real use even though every check in the spec passed, because the test file was
  written by hand.
- **How I checked:** I wrote a one-row file that starts with the bytes `EF BB BF` and ran
  `python grades.py bom.csv`: traceback. I changed the encoding to `utf-8-sig`, ran it
  again and got `avg 90.00 grade A`. Fixed in commit 5.

## 2. Silent assumption: every row has all six cells
- **What:** In step 3 the agent wrote `row[col].strip()`. It assumed every row has every
  column. When a row is cut short (for example `S001,Short Row,90,80`), `csv.DictReader`
  fills the missing cells with `None`, not `""`. The script crashed with
  `AttributeError: 'NoneType' object has no attribute 'strip'` and no other student was
  printed.
- **Why it matters:** One bad line stopped the whole report. That breaks the spec's idea
  of reporting a bad student and going on with the others.
- **How I checked:** I made a two-row file (one short row, one good row) and ran it:
  traceback. After the fix the short row prints
  `ERROR: row is too short, no 'assignment' column` and the good row is still graded.
  Fixed in commit 5.

## 3. Doubt: averaging only the marks that are present
- **What:** The spec says to average the marks that are present. The code does this, but
  it accepts any number of missing marks. A student with `100,,,40` (two exams missing)
  gets `avg 70.00 grade C (2 missing)`. One student can get a grade from half the work,
  and missing a weak exam can *raise* the average.
- **Why it matters:** This is a policy choice, not a code bug. The agent did not question
  it. A real course would more likely count a missing mark as 0, or refuse to grade after
  more than one missing mark.
- **How I checked:** I ran a file with that row and saw the output above. I did **not**
  change it: the rules file says the agent must ask before changing the spec. It is an
  open question for the spec.

## Smaller notes
- **Checked and fine:** `nan`, `inf` and `-5` are all rejected. `float("nan")` parses
  without error, but `0 <= nan <= 100` is False, so it reaches the ERROR line.
- **Version mismatch:** The rules file says Python 3.11, but this machine has 3.10.11.
  The script uses only the standard library and nothing new in 3.11, and it runs on
  3.10. I have not tested it on 3.11 itself.
- **Missing file:** `python grades.py nope.csv` prints a raw `FileNotFoundError`
  traceback. The spec does not cover this case.

## Bonus: Claude Code vs Copilot
<!-- Write two lines in your own words on how Claude Code felt different from Copilot. -->
