"""Practice programs: Slicing 2D Arrays

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Print the bottom-right 2 by 2 block of a 4 by 4 array.
# Evenly spaced values; the stop value is excluded
matrix = np.arange(16).reshape(4, 4)
# Slice: start is included, stop is excluded
print(matrix[2:, 2:])
# Expected output:
# [[10 11]
#  [14 15]]
