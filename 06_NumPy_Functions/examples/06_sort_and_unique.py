"""np.sort() and np.unique()

sort() orders values; unique() returns each value once, sorted.
"""

# Why do we use it?
# Ranking and finding categories.
#
# Syntax:
#     np.sort(a)
#     np.unique(a, return_counts=False)
#
# Simple explanation:
# np.sort() returns a new array.
#
# Common mistakes:
# - Expecting np.sort() to change the original.

import numpy as np

# Example 1: Sort numbers
# Build a NumPy array from Python values
data = np.array([3, 1, 2])
# Arrange the values in ascending order
print(np.sort(data))
print(data)
# Expected output:
# [1 2 3]
# [3 1 2]

# Example 2: Unique values
# Build a NumPy array from Python values
cities = np.array(["Pune", "Delhi", "Pune"])
# Keep one copy of each value, in sorted order
print(np.unique(cities))
# Expected output:
# ['Delhi' 'Pune']

# Example 3: Count each value
# Get each unique value and how often it appears
values, counts = np.unique(np.array([1, 2, 2, 3, 3, 3]), return_counts=True)
print(values)
print(counts)
# Expected output:
# [1 2 3]
# [1 2 3]
