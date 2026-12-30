"""Accessing and Updating Elements

Assign to an index or slice to change values.
"""

# Why do we use it?
# To correct or transform data.
#
# Syntax:
#     array[index] = value
#
# Simple explanation:
# A single value can fill a whole slice.
#
# Common mistakes:
# - Changing a slice and not expecting the original to change.

import numpy as np

# Example 1: Update one value
# Build a NumPy array from Python values
stock = np.array([5, 8, 0, 3])
# Change the value at this position
stock[2] = 10
print(stock)
# Expected output:
# [ 5  8 10  3]

# Example 2: Update a range
# Assign to every element in the slice
stock[:2] = 100
print(stock)
# Expected output:
# [100 100  10   3]

# Example 3: Update in 2D
# Create an array filled with zeros
seats = np.zeros((2, 3), dtype=int)
# Change the value at this position
seats[1, 2] = 1
seats[0] = 9
print(seats)
# Expected output:
# [[9 9 9]
#  [0 0 1]]
