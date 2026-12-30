"""Practice programs: Splitting Arrays

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Split 10 values into the first 8 and the last 2.
# Cut the array into parts
train, test = np.split(np.arange(10), [8])
print(train)
print(test)
# Expected output:
# [0 1 2 3 4 5 6 7]
# [8 9]
