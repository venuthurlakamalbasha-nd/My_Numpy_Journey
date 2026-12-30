"""np.where()

Chooses values based on a condition, or returns matching positions.
"""

# Why do we use it?
# An if/else for whole arrays.
#
# Syntax:
#     np.where(condition, value_if_true, value_if_false)
#     np.where(condition)
#
# Simple explanation:
# With only a condition it returns a tuple of index arrays.
#
# Common mistakes:
# - Giving only one of the two values.

import numpy as np

# Example 1: Pass or fail
# Build a NumPy array from Python values
marks = np.array([80, 30, 55])
# Choose values or find positions using a condition
print(np.where(marks >= 35, "Pass", "Fail"))
# Expected output:
# ['Pass' 'Fail' 'Pass']

# Example 2: Find positions
# Choose values or find positions using a condition
print(np.where(marks > 50)[0])
# Expected output:
# [0 2]

# Example 3: Replace negatives
# Build a NumPy array from Python values
data = np.array([4, -2, 7, -9])
# Choose values or find positions using a condition
print(np.where(data < 0, 0, data))
# Expected output:
# [4 0 7 0]
