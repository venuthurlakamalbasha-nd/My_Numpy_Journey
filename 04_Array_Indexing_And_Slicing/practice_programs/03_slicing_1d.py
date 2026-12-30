"""Practice programs: Slicing with Start, Stop and Step

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Print every second element of the numbers 1 to 10.
# Evenly spaced values; the stop value is excluded
print(np.arange(1, 11)[::2])
# Expected output:
# [1 3 5 7 9]
