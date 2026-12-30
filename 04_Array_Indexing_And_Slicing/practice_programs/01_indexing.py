"""Practice programs: Positive and Negative Indexing

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Print the first and last value of an array.
# Build a NumPy array from Python values
scores = np.array([50, 60, 70, 80])
# Read by position; counting starts at 0
print(scores[0], scores[-1])
# Expected output:
# 50 80
