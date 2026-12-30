"""Practice programs: np.where()

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Label numbers as Even or Odd.
# Build a NumPy array from Python values
nums = np.array([1, 2, 3])
# Choose values or find positions using a condition
print(np.where(nums % 2 == 0, "Even", "Odd"))
# Expected output:
# ['Odd' 'Even' 'Odd']
