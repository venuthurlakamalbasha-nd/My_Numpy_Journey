"""np.mean() and np.median()

Mean is the average. Median is the middle value after sorting.
"""

# Why do we use it?
# Median is less affected by extreme values.
#
# Syntax:
#     np.mean(a, axis=None)
#     np.median(a, axis=None)
#
# Simple explanation:
# With an even count the median averages the two middle values.
#
# Common mistakes:
# - Using the mean for data with large outliers.

import numpy as np

# Example 1: Mean and median
# Build a NumPy array from Python values
pay = np.array([20, 22, 25, 24, 200])
# Mean: the total divided by the count
print(np.mean(pay))
# Median: the middle value after sorting
print(np.median(pay))
# Expected output:
# 58.2
# 24.0

# Example 2: Even number of values
# Median: the middle value after sorting
print(np.median(np.array([4, 1, 3, 2])))
# Expected output:
# 2.5

# Example 3: By column
# Build a NumPy array from Python values
marks = np.array([[80, 90], [60, 70]])
# axis=0 works down each column
print(np.mean(marks, axis=0))
# Expected output:
# [70. 80.]
