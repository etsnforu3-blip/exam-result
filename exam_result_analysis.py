"""Examination Result Analysis System (no libraries used)
Concepts: Arrays (lists), Sorting (Selection + Bubble), Binary Search.
Run: python exam_result_analysis.py"""

SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]
MAX_MARKS = 100
PASS_MARK = 33

# Each student record is stored as an array (list):
# [roll_no, name, [marks...], total, percentage]
students = []

# Helper functions
def get_grade(percentage):
    """Return grade for a given percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    elif percentage >= 33:
        return "E"
    return "F"

def has_passed(marks):
    """Student passes only if every subject is >= PASS_MARK."""
    for m in marks:
        if m < PASS_MARK:
            return False
    return True

def read_int(prompt, low, high):
    """Keep asking until the user enters an integer between low and high."""
    while True:
        value = input(prompt).strip()
        if value.lstrip("-").isdigit():
            number = int(value)
            if low <= number <= high:
                return number
        print(f"  Please enter a whole number between {low} and {high}.")

def make_record(roll, name, marks):
    total = 0
    for m in marks:
        total += m
    percentage = total / len(SUBJECTS)
    return [roll, name, marks, total, percentage]

# Sorting algorithms (written by hand, no built-in sort)
def selection_sort_by_roll(arr):
    """Sort records in ascending order of roll number (in place)."""
    n = len(arr)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if arr[j][0] < arr[min_index][0]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]

def bubble_sort_by_total(arr):
    """Return a NEW list sorted by total marks, highest first."""
    result = arr[:]              # copy so the roll-sorted array stays intact
    n = len(result)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if result[j][3] < result[j + 1][3]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result

# Binary search (array must be sorted by roll number)
def binary_search_by_roll(arr, roll):
    """Return index of the student with this roll number, or -1."""
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid][0] == roll:
            return mid
        elif arr[mid][0] < roll:
            low = mid + 1
        else:
            high = mid - 1
    return -1

# Menu features
def add_student():
    print("\n--- Add Student ---")
    roll = read_int("Roll number (1-9999): ", 1, 9999)
    if binary_search_by_roll(students, roll) != -1:
        print("  A student with this roll number already exists.")
        return
    name = input("Name: ").strip()
    if name == "":
        print("  Name cannot be empty.")
        return
    marks = []
    for subject in SUBJECTS:
        marks.append(read_int(f"Marks in {subject} (0-{MAX_MARKS}): ", 0, MAX_MARKS))

    students.append(make_record(roll, name, marks))
    selection_sort_by_roll(students)      # keep array sorted for binary search
    print(f"  Student {name} added successfully.")

def load_sample_data():
    sample = [
        (104, "Aman",   [88, 92, 79, 85, 95]),
        (101, "Riya",   [95, 91, 89, 93, 98]),
        (107, "Karan",  [45, 38, 52, 60, 41]),
        (103, "Sneha",  [72, 68, 75, 80, 70]),
        (110, "Vikram", [30, 55, 48, 62, 58]),
        (102, "Pooja",  [66, 74, 61, 70, 77]),
        (105, "Rahul",  [55, 49, 58, 63, 52]),
        (108, "Neha",   [81, 85, 78, 90, 87]),
    ]
    added = 0
    for roll, name, marks in sample:
        if binary_search_by_roll(students, roll) == -1:
            students.append(make_record(roll, name, marks))
            selection_sort_by_roll(students)
            added += 1
    print(f"  Loaded {added} sample students.")

def print_header():
    line = f"{'Roll':<6}{'Name':<12}"
    for s in SUBJECTS:
        line += f"{s[:7]:>8}"
    line += f"{'Total':>7}{'%':>8}{'Grade':>7}{'Result':>8}"
    print(line)
    print("-" * len(line))

def print_row(record, rank=None):
    roll, name, marks, total, pct = record
    grade = get_grade(pct) if has_passed(marks) else "F"
    result = "PASS" if has_passed(marks) else "FAIL"
    line = f"{roll:<6}{name[:11]:<12}"
    for m in marks:
        line += f"{m:>8}"
    line += f"{total:>7}{pct:>8.2f}{grade:>7}{result:>8}"
    if rank is not None:
        line = f"{rank:<5}" + line
    print(line)

def view_all_students():
    print("\n--- All Students (sorted by Roll Number) ---")
    if not students:
        print("  No data yet.")
        return
    print_header()
    for record in students:
        print_row(record)

def show_rank_list():
    print("\n--- Rank List (sorted by Total Marks) ---")
    if not students:
        print("  No data yet.")
        return
    ranked = bubble_sort_by_total(students)
    print(f"{'Rank':<5}", end="")
    print_header()
    rank = 1
    for i in range(len(ranked)):
        # Students with equal totals share the same rank
        if i > 0 and ranked[i][3] < ranked[i - 1][3]:
            rank = i + 1
        print_row(ranked[i], rank)

def search_student():
    print("\n--- Search Student (Binary Search) ---")
    if not students:
        print("  No data yet.")
        return
    roll = read_int("Enter roll number to search: ", 1, 9999)
    index = binary_search_by_roll(students, roll)
    if index == -1:
        print("  Student not found.")
        return
    record = students[index]
    print(f"\n  Found at position {index + 1} in the sorted array.\n")
    print_header()
    print_row(record)
    print("\n  Subject-wise marks:")
    for i in range(len(SUBJECTS)):
        status = "" if record[2][i] >= PASS_MARK else "  <-- below pass mark"
        print(f"    {SUBJECTS[i]:<10}: {record[2][i]:>3}{status}")

def class_analysis():
    print("\n--- Class Analysis ---")
    n = len(students)
    if n == 0:
        print("  No data yet.")
        return

    # Subject-wise statistics using arrays
    print(f"\n{'Subject':<11}{'Average':>9}{'Highest':>9}{'Lowest':>9}")
    print("-" * 38)
    for s in range(len(SUBJECTS)):
        column = []                       # all marks for one subject
        for record in students:
            column.append(record[2][s])
        col_sum = 0
        highest = column[0]
        lowest = column[0]
        for value in column:
            col_sum += value
            if value > highest:
                highest = value
            if value < lowest:
                lowest = value
        avg = col_sum / n
        print(f"{SUBJECTS[s]:<11}{avg:>9.2f}{highest:>9}{lowest:>9}")

    passed = 0
    grades = ["A+", "A", "B", "C", "D", "E", "F"]
    grade_count = [0] * len(grades)       # array of counters
    total_pct = 0
    for record in students:
        total_pct += record[4]
        if has_passed(record[2]):
            passed += 1
            g = get_grade(record[4])
        else:
            g = "F"
        for k in range(len(grades)):
            if grades[k] == g:
                grade_count[k] += 1

    print(f"\nTotal students : {n}\nPassed         : {passed}\nFailed         : {n - passed}")
    print(f"Pass percentage: {passed / n * 100:.2f}%")
    print(f"Class average  : {total_pct / n:.2f}%")

    ranked = bubble_sort_by_total(students)
    print(f"Topper         : {ranked[0][1]} (Roll {ranked[0][0]}) "
          f"with {ranked[0][3]}/{MAX_MARKS * len(SUBJECTS)}")

    print("\nGrade distribution:")
    for i in range(len(grades)):
        print(f"  {grades[i]:<3}: {'#' * grade_count[i]} ({grade_count[i]})")

def subject_toppers():
    print("\n--- Subject Toppers ---")
    if not students:
        print("  No data yet.")
        return
    for s in range(len(SUBJECTS)):
        best = students[0]
        for record in students:
            if record[2][s] > best[2][s]:
                best = record
        print(f"  {SUBJECTS[s]:<10}: {best[1]} (Roll {best[0]}) - {best[2][s]}")

# Main menu
def main():
    print("=" * 50 + "\n     EXAMINATION RESULT ANALYSIS SYSTEM\n" + "=" * 50)

    while True:
        print("\n1. Add student")
        print("2. View all students (by roll number)")
        print("3. Rank list (by total marks)")
        print("4. Search student by roll number")
        print("5. Class analysis")
        print("6. Subject toppers")
        print("7. Load sample data")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            show_rank_list()
        elif choice == "4":
            search_student()
        elif choice == "5":
            class_analysis()
        elif choice == "6":
            subject_toppers()
        elif choice == "7":
            load_sample_data()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("  Invalid choice, try again.")

if __name__ == "__main__":
    main()
