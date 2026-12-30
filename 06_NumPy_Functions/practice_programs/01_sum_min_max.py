"""Practice programs: np.sum(), np.min(), np.max()

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Find the range (max minus min) of some values.
# Build a NumPy array from Python values
values = np.array([8, 3, 15, 6])
# Find the largest value
print(np.max(values) - np.min(values))
# Expected output:
# 12
