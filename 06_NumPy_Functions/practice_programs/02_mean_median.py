"""Practice programs: np.mean() and np.median()

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Print the mean and median of 5, 7, 9, 100.
# Build a NumPy array from Python values
data = np.array([5, 7, 9, 100])
# Mean: the total divided by the count
print(np.mean(data), np.median(data))
# Expected output:
# 30.25 8.0
