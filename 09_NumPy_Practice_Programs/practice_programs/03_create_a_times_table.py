"""Program 3: Create a times table

Problem statement:
    Print the multiplication table of 7.

Logic:
    Multiply the numbers 1 to 10 by 7.
"""

import numpy as np

# Evenly spaced values; the stop value is excluded
table = 7 * np.arange(1, 11)
print(table)

# Expected output:
# [ 7 14 21 28 35 42 49 56 63 70]

# Explanation: Multiply the numbers 1 to 10 by 7. In the code: evenly spaced
# values; the stop value is excluded.
