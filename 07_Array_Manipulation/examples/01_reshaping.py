"""Reshaping Arrays

Changing the shape while keeping the same number of elements.
"""

# Why do we use it?
# To turn a list into rows and columns.
#
# Syntax:
#     a.reshape(rows, cols)
#
# Simple explanation:
# -1 asks NumPy to work out that dimension.
#
# Common mistakes:
# - Reshaping 7 values into (2, 3).

import numpy as np

# Example 1: Automatic dimension
# Evenly spaced values; the stop value is excluded
months = np.arange(1, 13)
# Rearrange the same values into a new shape
print(months.reshape(4, -1))
# Expected output:
# [[ 1  2  3]
#  [ 4  5  6]
#  [ 7  8  9]
#  [10 11 12]]

# Example 2: Make a column
# Rearrange the same values into a new shape
print(np.array([1, 2, 3]).reshape(-1, 1))
# Expected output:
# [[1]
#  [2]
#  [3]]

# Example 3: Impossible shape
# Catch the error instead of stopping the program
try:
    # Evenly spaced values; the stop value is excluded
    np.arange(7).reshape(2, 3)
except ValueError:
    print("Cannot reshape 7 values into (2, 3)")
# Expected output:
# Cannot reshape 7 values into (2, 3)
