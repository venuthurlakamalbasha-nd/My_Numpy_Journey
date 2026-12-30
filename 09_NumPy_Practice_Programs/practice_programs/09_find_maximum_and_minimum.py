"""Program 9: Find maximum and minimum

Problem statement:
    Find the highest and lowest score.

Logic:
    Use max() and min().
"""

import numpy as np

# Build a NumPy array from Python values
scores = np.array([67, 91, 45, 78])
# Find the largest value
print("Highest:", scores.max())
# Find the smallest value
print("Lowest:", scores.min())

# Expected output:
# Highest: 91
# Lowest: 45

# Explanation: Use max() and min(). In the code: find the largest value; find
# the smallest value.
