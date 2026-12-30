"""Even, Odd and Greater-Than Filters

Common filters built with %, > and Boolean indexing.
"""

# Why do we use it?
# Frequent interview exercises.
#
# Syntax:
#     a[a % 2 == 0]
#     a[a % 2 != 0]
#     a[a > n]
#
# Simple explanation:
# The result is a new 1D array.
#
# Common mistakes:
# - Writing a % 2 == 0 without using it inside a[...].

import numpy as np

# Example 1: Even numbers
# Evenly spaced values; the stop value is excluded
nums = np.arange(1, 13)
# Keep only the elements where the condition is True
print(nums[nums % 2 == 0])
# Expected output:
# [ 2  4  6  8 10 12]

# Example 2: Odd numbers
# Keep only the elements where the condition is True
print(nums[nums % 2 != 0])
# Expected output:
# [ 1  3  5  7  9 11]

# Example 3: Greater than a given number
limit = 8
# Keep only the elements where the condition is True
print(nums[nums > limit])
# Expected output:
# [ 9 10 11 12]
