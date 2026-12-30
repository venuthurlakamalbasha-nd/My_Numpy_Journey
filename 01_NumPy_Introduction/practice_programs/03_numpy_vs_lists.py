"""Practice programs: NumPy Arrays vs Python Lists

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Convert a list of marks to an array and add 5 grace marks to each.
# Build a NumPy array from Python values
marks = np.array([45, 60, 75])
# The operation is applied element by element
print(marks + 5)
# Expected output:
# [50 65 80]
