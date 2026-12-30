"""np.full()

Creates an array filled with a value you choose.
"""

# Why do we use it?
# For default values.
#
# Syntax:
#     np.full(shape, fill_value, dtype=None)
#
# Simple explanation:
# The data type follows the fill value unless given.
#
# Common mistakes:
# - Swapping the order of shape and fill value.

import numpy as np

# Example 1: A row of sevens
# Create an array filled with the chosen value
print(np.full(4, 7))
# Expected output:
# [7 7 7 7]

# Example 2: A 2 by 3 table
# Create an array filled with the chosen value
print(np.full((2, 3), 2.5))
# Expected output:
# [[2.5 2.5 2.5]
#  [2.5 2.5 2.5]]

# Example 3: Text values
# Create an array filled with the chosen value
print(np.full(3, "NA"))
# Expected output:
# ['NA' 'NA' 'NA']
