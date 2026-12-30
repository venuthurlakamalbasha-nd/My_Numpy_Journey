"""Practice programs: Accessing and Updating Elements

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Replace the last element with 99.
# Build a NumPy array from Python values
values = np.array([1, 2, 3])
# Change the value at this position
values[-1] = 99
print(values)
# Expected output:
# [ 1  2 99]
