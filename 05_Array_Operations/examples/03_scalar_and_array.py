"""Scalar vs Array-to-Array Operations

A scalar is a single number. It applies to every element.
"""

# Why do we use it?
# Unit conversion, tax, discounts.
#
# Syntax:
#     array * scalar
#     array1 + array2
#
# Simple explanation:
# Array-to-array operations need compatible shapes.
#
# Common mistakes:
# - Adding arrays of lengths 3 and 4, which raises ValueError.

import numpy as np

# Example 1: Scalar operation
# Build a NumPy array from Python values
salary = np.array([20000, 30000, 40000])
# The operation is applied element by element
print(salary * 1.10)
# Expected output:
# [22000. 33000. 44000.]

# Example 2: Array operation
# Build a NumPy array from Python values
bonus = np.array([1000, 2000, 3000])
# The operation is applied element by element
print(salary + bonus)
# Expected output:
# [21000 32000 43000]

# Example 3: Shape mismatch
# Catch the error instead of stopping the program
try:
    # Build a NumPy array from Python values
    np.array([1, 2, 3]) + np.array([1, 2, 3, 4])
except ValueError:
    print("Shapes do not match")
# Expected output:
# Shapes do not match
