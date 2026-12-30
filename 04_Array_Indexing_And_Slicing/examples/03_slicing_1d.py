"""Slicing with Start, Stop and Step

Slicing takes a part of an array.
"""

# Why do we use it?
# To work with a range of values.
#
# Syntax:
#     array[start:stop:step]
#
# Simple explanation:
# stop is excluded. Missing parts mean from the beginning or to the end.
#
# Common mistakes:
# - Expecting the stop position to be included.

import numpy as np

# Example 1: Start and stop
# Evenly spaced values; the stop value is excluded
nums = np.arange(10, 101, 10)
# Slice: start is included, stop is excluded
print(nums[2:5])
# Expected output:
# [30 40 50]

# Example 2: Missing start or stop
# Slice: start is included, stop is excluded
print(nums[:3])
print(nums[7:])
# Expected output:
# [10 20 30]
# [ 80  90 100]

# Example 3: Step and reverse
# Slice: start is included, stop is excluded
print(nums[::3])
# A step of -1 reads the array backwards
print(nums[::-1])
# Expected output:
# [ 10  40  70 100]
# [100  90  80  70  60  50  40  30  20  10]
