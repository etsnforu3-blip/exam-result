# Examination Result Analysis System

A console-based Python application for storing and analyzing examination results. The project uses only Python standard features and implements sorting and searching algorithms manually, rather than relying on built-in sorting or search libraries.

## Features

- Add a student with a unique roll number and marks for five subjects
- View all students sorted by roll number
- Generate a rank list sorted by total marks
- Search for a student using binary search
- Calculate class averages, highest and lowest subject marks
- Report pass/fail totals and pass percentage
- Display grade distribution and the overall topper
- Find the topper for each subject
- Load predefined sample student data

## Subjects and Rules

The application manages these subjects:

- Maths
- Physics
- Chemistry
- English
- Computer

Each subject is graded out of 100 marks. A student is marked as passed only when the marks in every subject are at least 33.

| Percentage | Grade |
| --- | --- |
| 90 and above | A+ |
| 80 and above | A |
| 70 and above | B |
| 60 and above | C |
| 50 and above | D |
| 33 and above | E |
| Below 33 | F |

Failing in any subject assigns an overall grade of `F`, regardless of the calculated percentage.

## Requirements

- Python 3.8 or newer
- No external Python packages

## Getting Started

From the project directory, run:

```powershell
python exam_result_analysis.py
```

For a system where Python is installed under a different command name, use:

```powershell
py exam_result_analysis.py
```

## Menu

```text
1. Add student
2. View all students (by roll number)
3. Rank list (by total marks)
4. Search student by roll number
5. Class analysis
6. Subject toppers
7. Load sample data
0. Exit
```

Choose **Load sample data** first to quickly explore the reports. Data is held in memory and is reset whenever the program exits.

## Project Structure

```text
exam-result-main/
|-- exam_result_analysis.py  # Main application
`-- README.md                 # Project documentation
```

## Implementation Notes

- Student records are stored as lists:
  `[roll_number, name, subject_marks, total_marks, percentage]`
- Selection sort keeps records ordered by roll number.
- Bubble sort creates a descending rank list by total marks.
- Binary search finds a student in the roll-number-sorted record list.
- Subject analysis uses lists to collect and summarize each subject's marks.
- Equal total marks receive the same rank in the rank list.

## Example Run

```text
==================================================
     EXAMINATION RESULT ANALYSIS SYSTEM
==================================================

1. Add student
2. View all students (by roll number)
3. Rank list (by total marks)
4. Search student by roll number
5. Class analysis
6. Subject toppers
7. Load sample data
0. Exit
Choose an option: 7
  Loaded 8 sample students.
```
