"""np.round() and np.abs()

round() limits decimal places; abs() removes the minus sign.
"""

# Why do we use it?
# Clean reports and size of differences.
#
# Syntax:
#     np.round(a, decimals=0)
#     np.abs(a)
#
# Simple explanation:
# Halves go to the nearest even number: 2.5 becomes 2.
#
# Common mistakes:
# - Expecting 2.5 to round up to 3.

import numpy as np

# Example 1: Round to 2 places
# Round to the requested decimal places
print(np.round(np.array([3.14159, 2.71828]), 2))
# Expected output:
# [3.14 2.72]

# Example 2: Halves round to even
# Round to the requested decimal places
print(np.round(np.array([0.5, 1.5, 2.5])))
# Expected output:
# [0. 2. 2.]

# Example 3: Absolute differences
# Build a NumPy array from Python values
actual = np.array([100, 200])
predicted = np.array([110, 180])
# Remove the minus sign
print(np.abs(actual - predicted))
# Expected output:
# [10 20]
