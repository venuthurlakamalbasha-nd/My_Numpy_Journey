"""np.zeros()

Creates an array filled with 0.
"""

# Why do we use it?
# To prepare space for results.
#
# Syntax:
#     np.zeros(shape, dtype=float)
#
# Simple explanation:
# Pass a number for 1D or a tuple for more dimensions.
#
# Common mistakes:
# - Writing np.zeros(2, 3); the shape must be a tuple: np.zeros((2, 3)).

import numpy as np

# Example 1: 1D zeros
# Create an array filled with zeros
print(np.zeros(4))
# Expected output:
# [0. 0. 0. 0.]

# Example 2: 2D zeros
# Create an array filled with zeros
print(np.zeros((2, 3)))
# Expected output:
# [[0. 0. 0.]
#  [0. 0. 0.]]

# Example 3: Integer zeros
# Create an array filled with zeros
print(np.zeros(3, dtype=int))
# Expected output:
# [0 0 0]
