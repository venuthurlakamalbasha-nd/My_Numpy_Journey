"""Practice programs: Sorting Arrays

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Print the positions that would sort 40, 10, 30.
# argsort gives the positions that would sort the array
print(np.argsort(np.array([40, 10, 30])))
# Expected output:
# [1 2 0]
