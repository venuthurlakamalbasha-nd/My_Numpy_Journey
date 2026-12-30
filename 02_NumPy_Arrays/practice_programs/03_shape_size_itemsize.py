"""Practice programs: shape, size and itemsize

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Print the shape and size of a 3D array with shape (2, 2, 2).
# Build a NumPy array from Python values
cube = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
# shape is the length of each dimension
print(cube.shape, cube.size)
# Expected output:
# (2, 2, 2) 8
