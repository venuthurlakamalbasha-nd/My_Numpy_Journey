"""np.linspace()

Creates a chosen number of equally spaced values between two points.
"""

# Why do we use it?
# For chart axes and ranges.
#
# Syntax:
#     np.linspace(start, stop, num=50)
#
# Simple explanation:
# The stop value is included by default.
#
# Common mistakes:
# - Confusing num (how many values) with a step size.

import numpy as np

# Example 1: Five points from 0 to 1
# A fixed number of evenly spaced values
print(np.linspace(0, 1, 5))
# Expected output:
# [0.   0.25 0.5  0.75 1.  ]

# Example 2: Three points from 10 to 20
# A fixed number of evenly spaced values
print(np.linspace(10, 20, 3))
# Expected output:
# [10. 15. 20.]

# Example 3: Exclude the end
# A fixed number of evenly spaced values
print(np.linspace(0, 10, 5, endpoint=False))
# Expected output:
# [0. 2. 4. 6. 8.]
