"""Project 1: Student Marks Analysis.

Analyses marks of six students in three subjects (each out of 100).
A student passes only with at least 35 in every subject.
All names and marks are invented sample data.
"""

import numpy as np

PASS_MARK = 35

NAMES = np.array(["Asha", "Bharat", "Charu", "Dinesh", "Esha", "Farid"])
SUBJECTS = np.array(["Maths", "Science", "English"])

# Rows are students, columns are subjects.
MARKS = np.array([
    [88, 92, 79],
    [45, 38, 52],
    [95, 89, 91],
    [30, 55, 61],
    [67, 72, 70],
    [50, 33, 48],
])


def show_student_report(totals, averages, passed):
    """Print one line per student, best total first."""
    print("STUDENT PERFORMANCE (ranked by total)")
    order = np.argsort(totals)[::-1]
    for rank, i in enumerate(order, start=1):
        result = "Pass" if passed[i] else "Fail"
        print(f"{rank}. {NAMES[i]:<7} total={totals[i]:<4} "
              f"average={averages[i]:.2f}  {result}")


def main():
    """Run the analysis."""
    totals = MARKS.sum(axis=1)          # one total per student
    averages = MARKS.mean(axis=1)
    passed = np.all(MARKS >= PASS_MARK, axis=1)

    show_student_report(totals, averages, passed)

    print("\nPassed:", ", ".join(NAMES[passed]))
    print("Failed:", ", ".join(NAMES[~passed]))

    print("\nSUBJECT-WISE ANALYSIS")
    for j, subject in enumerate(SUBJECTS):
        column = MARKS[:, j]
        print(f"{subject:<8} average={column.mean():.2f} "
              f"highest={column.max()} ({NAMES[column.argmax()]}) "
              f"lowest={column.min()} ({NAMES[column.argmin()]})")

    print("\nClass topper:", NAMES[totals.argmax()])
    print(f"Class average: {MARKS.mean():.2f}")
    print(f"Pass percentage: {passed.mean() * 100:.1f}%")


if __name__ == "__main__":
    main()


# Expected output:
# STUDENT PERFORMANCE (ranked by total)
# 1. Charu   total=275  average=91.67  Pass
# 2. Asha    total=259  average=86.33  Pass
# 3. Esha    total=209  average=69.67  Pass
# 4. Dinesh  total=146  average=48.67  Fail
# 5. Bharat  total=135  average=45.00  Pass
# 6. Farid   total=131  average=43.67  Fail
#
# Passed: Asha, Bharat, Charu, Esha
# Failed: Dinesh, Farid
#
# SUBJECT-WISE ANALYSIS
# Maths    average=62.50 highest=95 (Charu) lowest=30 (Dinesh)
# Science  average=63.17 highest=92 (Asha) lowest=33 (Farid)
# English  average=66.83 highest=91 (Charu) lowest=48 (Farid)
#
# Class topper: Charu
# Class average: 64.17
# Pass percentage: 66.7%
