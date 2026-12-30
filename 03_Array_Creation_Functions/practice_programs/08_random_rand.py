"""Practice programs: np.random.rand()

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Generate 5 random numbers between 0 and 10.
# Fix the seed so the random numbers repeat on every run
np.random.seed(1)
# Random decimals from 0 up to (not including) 1
print(np.round(np.random.rand(5) * 10, 2))
# Expected output:
# [4.17 7.2  0.   3.02 1.47]
