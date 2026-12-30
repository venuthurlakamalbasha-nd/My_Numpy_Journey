"""Program 6: Find array dimensions

Problem statement:
    Find the number of dimensions of three arrays.

Logic:
    Read the ndim attribute.
"""

import numpy as np

# Create an array filled with ones
for array in (np.array([1]), np.ones((2, 2)), np.ones((2, 2, 2))):
    # ndim is the number of dimensions
    print(array.ndim)

# Expected output:
# 1
# 2
# 3

# Explanation: Read the ndim attribute. In the code: create an array filled
# with ones; ndim is the number of dimensions.
