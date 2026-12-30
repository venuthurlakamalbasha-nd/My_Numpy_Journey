"""Slicing 2D Arrays

Rows and columns can be sliced together.
"""

# Why do we use it?
# To select a block of a table.
#
# Syntax:
#     array[row_slice, column_slice]
#
# Simple explanation:
# A colon alone means everything.
#
# Common mistakes:
# - Writing array[0:2][0:2], which slices rows twice.

import numpy as np

# Example 1: Top-left block
# Evenly spaced values; the stop value is excluded
grid = np.arange(1, 17).reshape(4, 4)
# Slice: start is included, stop is excluded
print(grid[:2, :2])
# Expected output:
# [[1 2]
#  [5 6]]

# Example 2: Last two rows
# Slice: start is included, stop is excluded
print(grid[-2:, :])
# Expected output:
# [[ 9 10 11 12]
#  [13 14 15 16]]

# Example 3: Alternate columns
# Slice: start is included, stop is excluded
print(grid[:, ::2])
# Expected output:
# [[ 1  3]
#  [ 5  7]
#  [ 9 11]
#  [13 15]]
