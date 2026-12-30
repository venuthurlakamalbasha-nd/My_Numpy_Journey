"""np.random.rand()

Creates random decimals from 0 up to, but not including, 1.
"""

# Why do we use it?
# For sample data and simulations.
#
# Syntax:
#     np.random.rand(d0, d1, ...)
#
# Simple explanation:
# np.random.seed() makes the same numbers appear on every run.
#
# Common mistakes:
# - Passing a tuple. Write rand(2, 3), not rand((2, 3)).

import numpy as np

# Example 1: Three random numbers
# Fix the seed so the random numbers repeat on every run
np.random.seed(42)
# Random decimals from 0 up to (not including) 1
print(np.round(np.random.rand(3), 3))
# Expected output:
# [0.375 0.951 0.732]

# Example 2: A 2 by 2 table
# Random decimals from 0 up to (not including) 1
print(np.round(np.random.rand(2, 2), 3))
# Expected output:
# [[0.599 0.156]
#  [0.156 0.058]]

# Example 3: Scale to the range 0 to 100
# Random decimals from 0 up to (not including) 1
print(np.round(np.random.rand(4) * 100, 1))
# Expected output:
# [86.6 60.1 70.8  2.1]
