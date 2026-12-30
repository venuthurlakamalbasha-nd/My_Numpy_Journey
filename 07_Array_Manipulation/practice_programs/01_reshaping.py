"""Practice programs: Reshaping Arrays

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Reshape 24 values into shape (2, 3, 4) and print the shape.
# Evenly spaced values; the stop value is excluded
print(np.arange(24).reshape(2, 3, 4).shape)
# Expected output:
# (2, 3, 4)
