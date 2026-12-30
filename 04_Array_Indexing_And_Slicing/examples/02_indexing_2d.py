"""Two-Dimensional Indexing

A 2D element is located by row and column.
"""

# Why do we use it?
# Tables are two-dimensional.
#
# Syntax:
#     array[row, column]
#
# Simple explanation:
# array[1] alone returns the whole second row.
#
# Common mistakes:
# - Mixing up the order: row comes first.

import numpy as np

# Example 1: One element
# Build a NumPy array from Python values
grid = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
# Read by position; counting starts at 0
print(grid[0, 1])
print(grid[2, -1])
# Expected output:
# 20
# 90

# Example 2: A full row
# Read by position; counting starts at 0
print(grid[1])
# Expected output:
# [40 50 60]

# Example 3: A full column
# Slice: start is included, stop is excluded
print(grid[:, 2])
# Expected output:
# [30 60 90]
