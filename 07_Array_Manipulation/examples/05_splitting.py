"""Splitting Arrays

Cutting one array into several parts.
"""

# Why do we use it?
# For example training and testing parts of data.
#
# Syntax:
#     np.split(a, parts)
#     np.array_split(a, parts)
#     np.hsplit(a, parts)
#
# Simple explanation:
# split() needs equal parts; array_split() allows unequal ones.
#
# Common mistakes:
# - Using split() when the length does not divide evenly.

import numpy as np

# Example 1: Equal parts
# Cut the array into parts
first, second, third = np.split(np.arange(6), 3)
print(first, second, third)
# Expected output:
# [0 1] [2 3] [4 5]

# Example 2: Unequal parts
# Cut the array into parts
for part in np.array_split(np.arange(7), 3):
    print(part)
# Expected output:
# [0 1 2]
# [3 4]
# [5 6]

# Example 3: Split columns
# Cut the array into parts
left, right = np.hsplit(np.arange(8).reshape(2, 4), 2)
print(left)
print(right)
# Expected output:
# [[0 1]
#  [4 5]]
# [[2 3]
#  [6 7]]
