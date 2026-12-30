"""Removing Duplicates

Keeping only one of each value.
"""

# Why do we use it?
# Cleaning repeated records.
#
# Syntax:
#     np.unique(a)
#     np.unique(a, axis=0)
#     np.unique(a, return_index=True)
#
# Simple explanation:
# unique() sorts the result; return_index helps keep the first-seen order.
#
# Common mistakes:
# - Expecting the original order to be kept.

import numpy as np

# Example 1: Unique IDs
# Build a NumPy array from Python values
ids = np.array([5, 3, 5, 1, 3])
# Keep one copy of each value, in sorted order
print(np.unique(ids))
# Expected output:
# [1 3 5]

# Example 2: Keep first-seen order
# Also get the position where each value first appears
_, positions = np.unique(ids, return_index=True)
# Arrange the values in ascending order
print(ids[np.sort(positions)])
# Expected output:
# [5 3 1]

# Example 3: Unique rows
# Build a NumPy array from Python values
rows = np.array([[1, 2], [3, 4], [1, 2]])
# Keep one copy of each value, in sorted order
print(np.unique(rows, axis=0))
# Expected output:
# [[1 2]
#  [3 4]]
