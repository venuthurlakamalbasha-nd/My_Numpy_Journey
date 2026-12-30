"""Program 5: Create a border matrix

Problem statement:
    Make a 4 by 4 matrix with 1 on the border and 0 inside.

Logic:
    Fill with ones, then zero the inner slice.
"""

import numpy as np

# Create an array filled with ones
frame = np.ones((4, 4), dtype=int)
# Assign to every element in the slice
frame[1:-1, 1:-1] = 0
print(frame)

# Expected output:
# [[1 1 1 1]
#  [1 0 0 1]
#  [1 0 0 1]
#  [1 1 1 1]]

# Explanation: Fill with ones, then zero the inner slice. In the code: create
# an array filled with ones; assign to every element in the slice.
