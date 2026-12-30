"""Comparison Operators

==, !=, >, <, >= and <= compare each element and give True or False.
"""

# Why do we use it?
# They are the base of filtering.
#
# Syntax:
#     array > value
#
# Simple explanation:
# The result is a Boolean array.
#
# Common mistakes:
# - Using = instead of ==.

import numpy as np

# Example 1: Greater than
# Build a NumPy array from Python values
ages = np.array([15, 22, 18, 30])
# Comparing an array gives True/False for each element
print(ages > 18)
# Expected output:
# [False  True False  True]

# Example 2: Equal and not equal
# Comparing an array gives True/False for each element
print(ages == 18)
print(ages != 18)
# Expected output:
# [False False  True False]
# [ True  True False  True]

# Example 3: Count the matches
# Add the values (True counts as 1)
print(np.sum(ages >= 18))
# Expected output:
# 3
