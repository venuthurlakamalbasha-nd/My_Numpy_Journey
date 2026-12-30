"""np.empty()

Creates an array without setting its values.
"""

# Why do we use it?
# Slightly faster when you will overwrite every value.
#
# Syntax:
#     np.empty(shape, dtype=float)
#
# Simple explanation:
# The initial contents are whatever was in memory, so do not rely on them.
#
# Common mistakes:
# - Treating np.empty() as if it gave zeros.

import numpy as np

# Example 1: Only the shape is predictable
# Reserve space; the starting values are unpredictable
box = np.empty((2, 3))
# shape is the length of each dimension
print(box.shape)
# Expected output:
# (2, 3)

# Example 2: Fill before using
# Assign to every element in the slice
box[:] = 7
print(box)
# Expected output:
# [[7. 7. 7.]
#  [7. 7. 7.]]

# Example 3: Fill with a loop
# Reserve space; the starting values are unpredictable
squares = np.empty(5, dtype=int)
# Repeat the step for each item
for i in range(5):
    # Change the value at this position
    squares[i] = i ** 2
# Square of each value
print(squares)
# Expected output:
# [ 0  1  4  9 16]
