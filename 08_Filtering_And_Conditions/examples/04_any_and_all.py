"""np.any() and np.all()

any() is True if at least one value matches; all() if every value matches.
"""

# Why do we use it?
# Quick data checks.
#
# Syntax:
#     np.any(condition, axis=None)
#     np.all(condition, axis=None)
#
# Simple explanation:
# Use axis to check each row or column.
#
# Common mistakes:
# - Using Python's any() on a 2D array, which raises an error.

import numpy as np

# Example 1: Any
# Build a NumPy array from Python values
stock = np.array([4, 0, 9])
# True if at least one value matches
print(np.any(stock == 0))
# Expected output:
# True

# Example 2: All
# True if every value matches
print(np.all(stock > 0))
# Expected output:
# False

# Example 3: Check each row
# Build a NumPy array from Python values
marks = np.array([[40, 50], [20, 90]])
# axis=1 works across each row
print(np.all(marks >= 35, axis=1))
# Expected output:
# [ True False]
