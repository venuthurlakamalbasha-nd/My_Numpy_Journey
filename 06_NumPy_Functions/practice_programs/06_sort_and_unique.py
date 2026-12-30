"""Practice programs: np.sort() and np.unique()

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Sort numbers from largest to smallest.
# A step of -1 reads the array backwards
print(np.sort(np.array([4, 9, 1]))[::-1])
# Expected output:
# [9 4 1]
