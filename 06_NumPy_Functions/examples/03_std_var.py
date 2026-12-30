"""np.std() and np.var()

Variance is the average squared distance from the mean. Standard deviation
is its square root.
"""

# Why do we use it?
# To measure how spread out data is.
#
# Syntax:
#     np.var(a, ddof=0)
#     np.std(a, ddof=0)
#
# Simple explanation:
# ddof=1 gives the sample version used in statistics.
#
# Common mistakes:
# - Comparing with a tool that uses ddof=1 (pandas does by default).

import numpy as np

# Example 1: Spread of values
# Build a NumPy array from Python values
scores = np.array([2, 4, 4, 4, 5, 5, 7, 9])
# Variance: the average squared distance from the mean
print(np.var(scores))
# Standard deviation: how spread out the values are
print(np.std(scores))
# Expected output:
# 4.0
# 2.0

# Example 2: Same mean, different spread
# Build a NumPy array from Python values
steady = np.array([50, 50, 50])
varied = np.array([10, 50, 90])
# Standard deviation: how spread out the values are
print(np.std(steady))
print(np.round(np.std(varied), 2))
# Expected output:
# 0.0
# 32.66

# Example 3: Sample standard deviation
# Standard deviation: how spread out the values are
print(np.round(np.std(scores, ddof=1), 3))
# Expected output:
# 2.138
