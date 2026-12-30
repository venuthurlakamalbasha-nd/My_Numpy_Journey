"""Inspect an array first

Look at shape and type before calculating.
"""

import numpy as np

data = np.array([[1.5, 2.0], [3.0, 4.5]])
print(data.shape)
print(data.ndim)
print(data.dtype)
print(data.sum())

# Expected output:
# (2, 2)
# 2
# float64
# 11.0
