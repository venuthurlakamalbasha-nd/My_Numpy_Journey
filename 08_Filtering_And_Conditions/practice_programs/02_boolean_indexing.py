"""Practice programs: Boolean Indexing and Conditional Filtering

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Select temperatures from 20 to 30.
# Build a NumPy array from Python values
temps = np.array([18, 22, 35, 29])
# Keep only the elements where the condition is True
print(temps[(temps >= 20) & (temps <= 30)])
# Expected output:
# [22 29]
