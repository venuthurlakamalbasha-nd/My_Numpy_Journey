"""np.arange()

Creates evenly spaced values using a step, like range().
"""

# Why do we use it?
# To make sequences.
#
# Syntax:
#     np.arange(start, stop, step)
#
# Simple explanation:
# The stop value is not included.
#
# Common mistakes:
# - Expecting np.arange(1, 5) to include 5.

import numpy as np

# Example 1: Only stop
# Evenly spaced values; the stop value is excluded
print(np.arange(5))
# Expected output:
# [0 1 2 3 4]

# Example 2: Start, stop and step
# Evenly spaced values; the stop value is excluded
print(np.arange(2, 11, 2))
# Expected output:
# [ 2  4  6  8 10]

# Example 3: Counting down
# Evenly spaced values; the stop value is excluded
print(np.arange(5, 0, -1))
# Expected output:
# [5 4 3 2 1]
