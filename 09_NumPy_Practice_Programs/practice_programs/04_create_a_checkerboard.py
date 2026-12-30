"""Program 4: Create a checkerboard

Problem statement:
    Make a 4 by 4 board of 0 and 1.

Logic:
    Start with zeros and set alternate positions to 1.
"""

import numpy as np

# Create an array filled with zeros
board = np.zeros((4, 4), dtype=int)
# Assign to every element in the slice
board[::2, 1::2] = 1
board[1::2, ::2] = 1
print(board)

# Expected output:
# [[0 1 0 1]
#  [1 0 1 0]
#  [0 1 0 1]
#  [1 0 1 0]]

# Explanation: Start with zeros and set alternate positions to 1. In the code:
# create an array filled with zeros; assign to every element in the slice.
