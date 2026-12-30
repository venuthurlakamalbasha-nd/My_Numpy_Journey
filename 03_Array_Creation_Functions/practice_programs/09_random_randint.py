"""Practice programs: np.random.randint()

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Generate a 2 by 5 table of numbers from 1 to 50.
# Fix the seed so the random numbers repeat on every run
np.random.seed(7)
# Random whole numbers; the upper limit is excluded
print(np.random.randint(1, 51, size=(2, 5)))
# Expected output:
# [[48  5 26  4 20]
#  [24 40 29 15 24]]
