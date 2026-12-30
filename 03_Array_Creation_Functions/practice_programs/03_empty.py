"""Practice programs: np.empty()

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Make an empty array of 3 integers and fill it with 100.
# Reserve space; the starting values are unpredictable
slots = np.empty(3, dtype=int)
# Assign to every element in the slice
slots[:] = 100
print(slots)
# Expected output:
# [100 100 100]
