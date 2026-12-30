"""Practice programs: np.any() and np.all()

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Is there any negative value in 3, -1, 5?
# True if at least one value matches
print(np.any(np.array([3, -1, 5]) < 0))
# Expected output:
# True
