"""Boolean Indexing and Conditional Filtering

Using True/False values to select elements.
"""

# Why do we use it?
# To get only the rows you need.
#
# Syntax:
#     array[condition]
#     array[(c1) & (c2)]
#
# Simple explanation:
# Use & for and, | for or, ~ for not, with brackets around each condition.
#
# Common mistakes:
# - Writing "and" instead of &.

import numpy as np

# Example 1: One condition
# Build a NumPy array from Python values
prices = np.array([50, 500, 150, 900])
# Keep only the elements where the condition is True
print(prices[prices > 100])
# Expected output:
# [500 150 900]

# Example 2: Two conditions
# Keep only the elements where the condition is True
print(prices[(prices > 100) & (prices < 600)])
# Expected output:
# [500 150]

# Example 3: Either or not
# Keep only the elements where the condition is True
print(prices[(prices < 100) | (prices > 800)])
print(prices[~(prices > 100)])
# Expected output:
# [ 50 900]
# [50]
