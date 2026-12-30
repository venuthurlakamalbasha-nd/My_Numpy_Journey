"""Modulus and Power

% gives the remainder and ** raises to a power.
"""

# Why do we use it?
# To test divisibility and compute squares.
#
# Syntax:
#     a % n
#     a ** n
#
# Simple explanation:
# x % 2 == 0 means x is even.
#
# Common mistakes:
# - Using ^ for power. It is a bitwise operator.

import numpy as np

# Example 1: Remainder
# Evenly spaced values; the stop value is excluded
nums = np.arange(1, 7)
# ** raises to a power; % gives the remainder
print(nums % 2)
# Expected output:
# [1 0 1 0 1 0]

# Example 2: Power
# ** raises to a power; % gives the remainder
print(nums ** 2)
# Expected output:
# [ 1  4  9 16 25 36]

# Example 3: Array to the power of array
# ** raises to a power; % gives the remainder
print(np.array([2, 3, 4]) ** np.array([3, 2, 1]))
# Expected output:
# [8 9 4]
