"""Practice programs: np.reshape(), flatten() and np.transpose()

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Reshape 1 to 8 into 4 rows of 2.
# Evenly spaced values; the stop value is excluded
print(np.reshape(np.arange(1, 9), (4, 2)))
# Expected output:
# [[1 2]
#  [3 4]
#  [5 6]
#  [7 8]]
