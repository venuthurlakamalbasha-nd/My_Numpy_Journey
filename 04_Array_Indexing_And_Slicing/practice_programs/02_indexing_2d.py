"""Practice programs: Two-Dimensional Indexing

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Print the centre value of a 3 by 3 array.
# Evenly spaced values; the stop value is excluded
board = np.arange(1, 10).reshape(3, 3)
# Read by position; counting starts at 0
print(board[1, 1])
# Expected output:
# 5
