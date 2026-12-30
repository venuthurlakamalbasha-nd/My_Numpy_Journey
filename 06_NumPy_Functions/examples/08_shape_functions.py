"""np.reshape(), flatten() and np.transpose()

Functions that change the arrangement of values without changing them.
"""

# Why do we use it?
# Models and tools expect particular shapes.
#
# Syntax:
#     np.reshape(a, shape)
#     a.flatten()
#     np.transpose(a)
#
# Simple explanation:
# flatten() is an array method; there is no np.flatten() function.
#
# Common mistakes:
# - Calling np.flatten(a), which raises AttributeError.

import numpy as np

# Example 1: Reshape
# Evenly spaced values; the stop value is excluded
table = np.reshape(np.arange(6), (2, 3))
print(table)
# Expected output:
# [[0 1 2]
#  [3 4 5]]

# Example 2: Flatten
# Turn the array into one dimension
print(table.flatten())
# Expected output:
# [0 1 2 3 4 5]

# Example 3: Transpose
# Swap rows and columns
print(np.transpose(table))
# Expected output:
# [[0 3]
#  [1 4]
#  [2 5]]
