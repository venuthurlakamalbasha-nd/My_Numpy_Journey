"""np.ones()

Creates an array filled with 1.
"""

# Why do we use it?
# For starting values and counters.
#
# Syntax:
#     np.ones(shape, dtype=float)
#
# Simple explanation:
# Multiply by a number to fill with that number.
#
# Common mistakes:
# - Forgetting that the default type is float.

import numpy as np

# Example 1: 1D ones
# Create an array filled with ones
print(np.ones(3))
# Expected output:
# [1. 1. 1.]

# Example 2: 2D ones
# Create an array filled with ones
print(np.ones((2, 2), dtype=int))
# Expected output:
# [[1 1]
#  [1 1]]

# Example 3: Scale the ones
# Create an array filled with ones
print(np.ones(4, dtype=int) * 5)
# Expected output:
# [5 5 5 5]
