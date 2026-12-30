"""Practice programs: Copying Arrays and Array Views

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Show that assignment does not copy.
# Build a NumPy array from Python values
a = np.array([1, 2])
b = a
# Change the value at this position
b[0] = 7
print(a)
# Expected output:
# [7 2]
