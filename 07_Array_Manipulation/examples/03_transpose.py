"""Transpose

Rows become columns.
"""

# Why do we use it?
# To switch between student-wise and subject-wise views.
#
# Syntax:
#     a.T
#
# Simple explanation:
# A 1D array is unchanged by transpose.
#
# Common mistakes:
# - Expecting a 1D array to become a column.

import numpy as np

# Example 1: Swap rows and columns
# Build a NumPy array from Python values
marks = np.array([[80, 90, 70], [60, 75, 85]])
# Swap rows and columns
print(marks.T)
# Expected output:
# [[80 60]
#  [90 75]
#  [70 85]]

# Example 2: Shapes before and after
# Swap rows and columns
print(marks.shape, marks.T.shape)
# Expected output:
# (2, 3) (3, 2)

# Example 3: 1D stays the same
# Swap rows and columns
print(np.array([1, 2, 3]).T)
# Expected output:
# [1 2 3]
