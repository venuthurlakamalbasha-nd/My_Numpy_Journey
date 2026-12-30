"""Joining Tables Along an Axis

Adding new rows or columns to a table.
"""

# Why do we use it?
# New records or new features arrive.
#
# Syntax:
#     np.concatenate((a, b), axis=1)
#     np.column_stack((x, y))
#
# Simple explanation:
# The other dimension must match.
#
# Common mistakes:
# - Adding a row with the wrong number of columns.

import numpy as np

# Example 1: Add a row
# Build a NumPy array from Python values
table = np.array([[1, 2], [3, 4]])
# Join arrays along an existing axis
print(np.concatenate((table, [[5, 6]]), axis=0))
# Expected output:
# [[1 2]
#  [3 4]
#  [5 6]]

# Example 2: Add a column
# Join arrays along an existing axis
print(np.concatenate((table, [[9], [9]]), axis=1))
# Expected output:
# [[1 2 9]
#  [3 4 9]]

# Example 3: Build columns from 1D arrays
# Build a NumPy array from Python values
heights = np.array([150, 160])
weights = np.array([50, 60])
# Place 1D or 2D arrays side by side as columns
print(np.column_stack((heights, weights)))
# Expected output:
# [[150  50]
#  [160  60]]
