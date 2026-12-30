"""Creating Arrays with np.array()

An array is a grid of values of the same type. np.array() builds one from a
list or tuple.
"""

# Why do we use it?
# Almost all NumPy work starts with an array.
#
# Syntax:
#     np.array(object, dtype=None)
#
# Simple explanation:
# A list gives a 1D array; a list of lists gives a 2D array.
#
# Common mistakes:
# - Writing np.array(1, 2, 3). The values must be inside one list.

import numpy as np

# Example 1: From a list
# Build a NumPy array from Python values
ages = np.array([21, 22, 23])
print(ages)
# Expected output:
# [21 22 23]

# Example 2: From a tuple
# Build a NumPy array from Python values
point = np.array((4, 5))
print(point)
# Expected output:
# [4 5]

# Example 3: With a chosen data type
# Build a NumPy array from Python values
amounts = np.array([1, 2, 3], dtype=float)
print(amounts)
# Expected output:
# [1. 2. 3.]
