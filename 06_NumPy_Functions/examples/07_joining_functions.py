"""np.concatenate(), np.vstack(), np.hstack()

Functions that join arrays.
"""

# Why do we use it?
# To combine data from different sources.
#
# Syntax:
#     np.concatenate((a, b), axis=0)
#     np.vstack((a, b))
#     np.hstack((a, b))
#
# Simple explanation:
# vstack stacks on top; hstack places side by side.
#
# Common mistakes:
# - Passing arrays separately instead of inside a tuple.

import numpy as np

# Example 1: Concatenate
# Build a NumPy array from Python values
first = np.array([1, 2])
second = np.array([3, 4])
# Join arrays along an existing axis
print(np.concatenate((first, second)))
# Expected output:
# [1 2 3 4]

# Example 2: Vertical stack
# Stack arrays on top of each other
print(np.vstack((first, second)))
# Expected output:
# [[1 2]
#  [3 4]]

# Example 3: Horizontal stack
# Place arrays side by side
print(np.hstack((first, second)))
# Expected output:
# [1 2 3 4]
