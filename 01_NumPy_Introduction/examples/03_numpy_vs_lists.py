"""NumPy Arrays vs Python Lists

A list can hold mixed types. A NumPy array holds values of one type in a
compact block.
"""

# Why do we use it?
# Arrays use less memory and do maths much faster on large data.
#
# Syntax:
#     array = np.array(python_list)
#
# Simple explanation:
# Operators behave differently: + joins lists but adds arrays.
#
# Common mistakes:
# - Expecting list * 2 to double the values. It repeats the list.

import numpy as np

# Example 1: Multiplication
items = [1, 2, 3]
# The operation is applied element by element
print(items * 2)
# Build a NumPy array from Python values
print(np.array(items) * 2)
# Expected output:
# [1, 2, 3, 1, 2, 3]
# [2 4 6]

# Example 2: Addition
print([1, 2] + [3, 4])
# Build a NumPy array from Python values
print(np.array([1, 2]) + np.array([3, 4]))
# Expected output:
# [1, 2, 3, 4]
# [4 6]

# Example 3: Mixed types are converted to one type
# Build a NumPy array from Python values
mixed = np.array([1, 2.5, 3])
print(mixed)
# dtype is the type of the stored values
print(mixed.dtype)
# Expected output:
# [1.  2.5 3. ]
# float64
