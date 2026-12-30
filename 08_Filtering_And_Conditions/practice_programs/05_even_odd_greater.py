"""Practice programs: Even, Odd and Greater-Than Filters

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Print even numbers greater than 10 from 1 to 20.
# Evenly spaced values; the stop value is excluded
values = np.arange(1, 21)
# Keep only the elements where the condition is True
print(values[(values % 2 == 0) & (values > 10)])
# Expected output:
# [12 14 16 18 20]
