"""np.sqrt() and np.square()

Square root and square of each element.
"""

# Why do we use it?
# Used in distances and error measures.
#
# Syntax:
#     np.sqrt(a)
#     np.square(a)
#
# Simple explanation:
# Both work element by element.
#
# Common mistakes:
# - Taking sqrt of negative numbers, which gives nan with a warning.

import numpy as np

# Example 1: Square root
# Square root of each value
print(np.sqrt(np.array([4, 9, 16])))
# Expected output:
# [2. 3. 4.]

# Example 2: Square
# Square of each value
print(np.square(np.array([1, -2, 3])))
# Expected output:
# [1 4 9]

# Example 3: Root mean square error
# Build a NumPy array from Python values
errors = np.array([3, -4])
# Mean: the total divided by the count
print(np.round(np.sqrt(np.mean(np.square(errors))), 3))
# Expected output:
# 3.536
