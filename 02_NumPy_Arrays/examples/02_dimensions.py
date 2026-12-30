"""1D, 2D and 3D Arrays and ndim

The number of dimensions (axes) is given by ndim. 1D is a line, 2D a table,
3D a stack of tables.
"""

# Why do we use it?
# Data comes in different forms: a list of marks, a spreadsheet, an image.
#
# Syntax:
#     array.ndim
#
# Simple explanation:
# Count the opening square brackets at the start to guess the dimensions.
#
# Common mistakes:
# - Giving rows of different lengths, which raises an error.

import numpy as np

# Example 1: One dimension
# Build a NumPy array from Python values
one_d = np.array([1, 2, 3])
# ndim is the number of dimensions
print(one_d.ndim)
# Expected output:
# 1

# Example 2: Two dimensions
# Build a NumPy array from Python values
two_d = np.array([[1, 2, 3], [4, 5, 6]])
print(two_d)
# ndim is the number of dimensions
print(two_d.ndim)
# Expected output:
# [[1 2 3]
#  [4 5 6]]
# 2

# Example 3: Three dimensions
# Build a NumPy array from Python values
three_d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print(three_d)
# ndim is the number of dimensions
print(three_d.ndim)
# Expected output:
# [[[1 2]
#   [3 4]]
#
#  [[5 6]
#   [7 8]]]
# 3
