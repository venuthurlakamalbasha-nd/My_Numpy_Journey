"""Array Data Types and dtype

dtype tells what kind of values an array stores, for example int64, float64,
bool or text.
"""

# Why do we use it?
# The type affects memory use and results.
#
# Syntax:
#     array.dtype
#     array.astype(new_type)
#
# Simple explanation:
# astype() returns a new converted array.
#
# Common mistakes:
# - Putting a decimal into an integer array; the decimal part is dropped.

import numpy as np

# Example 1: Common types
# dtype is the type of the stored values
print(np.array([1, 2]).dtype)
print(np.array([1.5, 2.0]).dtype)
print(np.array([True, False]).dtype)
# Expected output:
# int64
# float64
# bool

# Example 2: Convert float to int
# Build a NumPy array from Python values
heights = np.array([5.9, 6.1])
# Convert to another data type
print(heights.astype(int))
# Expected output:
# [5 6]

# Example 3: Decimal lost in an integer array
# Build a NumPy array from Python values
counts = np.array([1, 2, 3])
# Change the value at this position
counts[0] = 9.8
print(counts)
# Expected output:
# [9 2 3]
