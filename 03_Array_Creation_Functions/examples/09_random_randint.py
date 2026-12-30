"""np.random.randint()

Creates random whole numbers in a range.
"""

# Why do we use it?
# For test data such as marks or sales.
#
# Syntax:
#     np.random.randint(low, high=None, size=None)
#
# Simple explanation:
# high is not included.
#
# Common mistakes:
# - Using high=100 when 100 should be possible; use 101.

import numpy as np

# Example 1: Ten digits
# Fix the seed so the random numbers repeat on every run
np.random.seed(42)
# Random whole numbers; the upper limit is excluded
print(np.random.randint(0, 10, size=10))
# Expected output:
# [6 3 7 4 6 9 2 6 7 4]

# Example 2: Marks table
# Random whole numbers; the upper limit is excluded
print(np.random.randint(35, 101, size=(3, 4)))
# Expected output:
# [[58 37 56 87]
#  [36 64 72 36]
#  [98 94 55 67]]

# Example 3: Dice rolls
# Random whole numbers; the upper limit is excluded
rolls = np.random.randint(1, 7, size=8)
print(rolls)
# Expected output:
# [4 2 6 5 4 1 1 3]
