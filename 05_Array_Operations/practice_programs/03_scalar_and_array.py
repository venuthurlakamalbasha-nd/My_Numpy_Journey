"""Practice programs: Scalar vs Array-to-Array Operations

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Convert Celsius 0, 25, 100 to Fahrenheit.
# Build a NumPy array from Python values
celsius = np.array([0, 25, 100])
# The operation is applied element by element
print(celsius * 9 / 5 + 32)
# Expected output:
# [ 32.  77. 212.]
