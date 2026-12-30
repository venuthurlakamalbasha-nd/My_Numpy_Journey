"""Practice programs: Broadcasting Basics

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Give 5, 0 and 2 extra marks per subject to two students.
# Build a NumPy array from Python values
marks = np.array([[60, 70, 80], [50, 65, 75]])
print(marks + np.array([5, 0, 2]))
# Expected output:
# [[65 70 82]
#  [55 65 77]]
