"""Practice programs: Joining Tables Along an Axis

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Append a total column to two rows of marks.
# Build a NumPy array from Python values
rows = np.array([[10, 20], [30, 40]])
# Place 1D or 2D arrays side by side as columns
print(np.column_stack((rows, rows.sum(axis=1))))
# Expected output:
# [[10 20 30]
#  [30 40 70]]
