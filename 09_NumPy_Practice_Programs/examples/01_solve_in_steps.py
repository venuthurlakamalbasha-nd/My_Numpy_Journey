"""Solve a problem in steps

Find the average of passing marks.
"""

import numpy as np

marks = np.array([20, 55, 70, 33, 90])

# Step 1: build the condition
passed = marks >= 35
print(passed)

# Step 2: filter
print(marks[passed])

# Step 3: summarise
print(marks[passed].mean())

# Expected output:
# [False  True  True False  True]
# [55 70 90]
# 71.66666666666667
