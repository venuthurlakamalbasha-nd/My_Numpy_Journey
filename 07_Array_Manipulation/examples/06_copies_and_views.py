"""Copying Arrays and Array Views

A view shares data with the original. A copy is independent.
"""

# Why do we use it?
# To avoid changing data by accident.
#
# Syntax:
#     a.copy()
#     a[1:3]
#
# Simple explanation:
# Basic slicing returns a view.
#
# Common mistakes:
# - Assuming b = a makes a copy. It is the same array.

import numpy as np

# Example 1: A slice is a view
# Build a NumPy array from Python values
original = np.array([1, 2, 3, 4])
# Slice: start is included, stop is excluded
part = original[:2]
# Change the value at this position
part[0] = 50
print(original)
# Expected output:
# [50  2  3  4]

# Example 2: A copy is separate
# Make an independent copy
safe = original.copy()
# Change the value at this position
safe[1] = 99
print(original)
print(safe)
# Expected output:
# [50  2  3  4]
# [50 99  3  4]

# Example 3: Check shared memory
# Check whether two arrays use the same data
print(np.shares_memory(original, part))
print(np.shares_memory(original, safe))
# Expected output:
# True
# False
