"""Practice programs: Transpose

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Print the second column of a table using transpose.
# Build a NumPy array from Python values
grid = np.array([[1, 2], [3, 4]])
# Swap rows and columns
print(grid.T[1])
# Expected output:
# [2 4]
