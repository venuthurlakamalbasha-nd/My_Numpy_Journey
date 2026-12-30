"""Addition, Subtraction, Multiplication, Division

Arithmetic on arrays happens element by element.
"""

# Why do we use it?
# No loop is needed.
#
# Syntax:
#     a + b
#     a - b
#     a * b
#     a / b
#
# Simple explanation:
# Arrays of the same shape pair up by position.
#
# Common mistakes:
# - Thinking * is matrix multiplication. Use @ for that.

import numpy as np

# Example 1: Add and subtract
# Build a NumPy array from Python values
a = np.array([10, 20, 30])
b = np.array([2, 4, 5])
# The operation is applied element by element
print(a + b)
print(a - b)
# Expected output:
# [12 24 35]
# [ 8 16 25]

# Example 2: Multiply
# The operation is applied element by element
print(a * b)
# Expected output:
# [ 20  80 150]

# Example 3: Divide
# The operation is applied element by element
print(a / b)
# Expected output:
# [5. 5. 6.]
