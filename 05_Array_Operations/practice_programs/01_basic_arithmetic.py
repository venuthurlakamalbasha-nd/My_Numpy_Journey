"""Practice programs: Addition, Subtraction, Multiplication, Division

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Find profit from revenue and cost arrays.
# Build a NumPy array from Python values
revenue = np.array([500, 700])
cost = np.array([300, 450])
# The operation is applied element by element
print(revenue - cost)
# Expected output:
# [200 250]
