"""np.sum(), np.min(), np.max()

Total, smallest and largest values.
"""

# Why do we use it?
# Basic summary of data.
#
# Syntax:
#     np.sum(a, axis=None)
#     np.min(a)
#     np.max(a)
#
# Simple explanation:
# axis=0 works down the columns, axis=1 across the rows.
#
# Common mistakes:
# - Mixing up axis 0 and axis 1.

import numpy as np

# Example 1: Whole array
# Build a NumPy array from Python values
sales = np.array([[10, 20, 30], [40, 50, 60]])
# Add the values (True counts as 1)
print(np.sum(sales))
# Find the largest value
print(np.min(sales), np.max(sales))
# Expected output:
# 210
# 10 60

# Example 2: Column totals
# axis=0 works down each column
print(np.sum(sales, axis=0))
# Expected output:
# [50 70 90]

# Example 3: Row maximum
# axis=1 works across each row
print(np.max(sales, axis=1))
# Expected output:
# [30 60]
