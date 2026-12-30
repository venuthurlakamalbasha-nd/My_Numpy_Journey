"""np.eye()

Creates a table with 1 on the diagonal and 0 elsewhere (identity matrix).
"""

# Why do we use it?
# Used in matrix calculations.
#
# Syntax:
#     np.eye(rows, cols=None, k=0, dtype=float)
#
# Simple explanation:
# k moves the diagonal up or down.
#
# Common mistakes:
# - Using np.ones() when an identity matrix is needed.

import numpy as np

# Example 1: 3 by 3 identity
# Ones on a diagonal, zeros elsewhere
print(np.eye(3, dtype=int))
# Expected output:
# [[1 0 0]
#  [0 1 0]
#  [0 0 1]]

# Example 2: Not square
# Ones on a diagonal, zeros elsewhere
print(np.eye(2, 3, dtype=int))
# Expected output:
# [[1 0 0]
#  [0 1 0]]

# Example 3: Shifted diagonal
# Ones on a diagonal, zeros elsewhere
print(np.eye(3, k=1, dtype=int))
# Expected output:
# [[0 1 0]
#  [0 0 1]
#  [0 0 0]]
