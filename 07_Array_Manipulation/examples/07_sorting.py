"""Sorting Arrays

Arranging values in order, in 1D or 2D.
"""

# Why do we use it?
# Ranking and reports.
#
# Syntax:
#     np.sort(a, axis=-1)
#     a.sort()
#     np.argsort(a)
#
# Simple explanation:
# a.sort() changes the array itself; argsort() gives the positions.
#
# Common mistakes:
# - Writing a = a.sort(), which makes a equal to None.

import numpy as np

# Example 1: Sort in place
# Build a NumPy array from Python values
data = np.array([30, 10, 20])
# Arrange the values in ascending order
data.sort()
print(data)
# Expected output:
# [10 20 30]

# Example 2: Sort rows and columns
# Build a NumPy array from Python values
grid = np.array([[3, 1], [2, 4]])
# axis=1 works across each row
print(np.sort(grid, axis=1))
# axis=0 works down each column
print(np.sort(grid, axis=0))
# Expected output:
# [[1 3]
#  [2 4]]
# [[2 1]
#  [3 4]]

# Example 3: Order names by score
# Build a NumPy array from Python values
names = np.array(["Ravi", "Sita", "John"])
scores = np.array([70, 90, 80])
# argsort gives the positions that would sort the array
print(names[np.argsort(scores)[::-1]])
# Expected output:
# ['Sita' 'John' 'Ravi']
