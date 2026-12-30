"""Broadcasting Basics

Broadcasting lets NumPy combine arrays of different but compatible shapes.
"""

# Why do we use it?
# Avoids writing loops or copying data.
#
# Syntax:
#     table + row
#
# Simple explanation:
# Compare shapes from the right. Each pair must be equal or 1.
#
# Common mistakes:
# - Trying to add a length-2 row to a table with 3 columns.

import numpy as np

# Example 1: Scalar with a table
# Build a NumPy array from Python values
table = np.array([[1, 2, 3], [4, 5, 6]])
# The operation is applied element by element
print(table + 10)
# Expected output:
# [[11 12 13]
#  [14 15 16]]

# Example 2: Row added to each row
# Build a NumPy array from Python values
print(table + np.array([100, 200, 300]))
# Expected output:
# [[101 202 303]
#  [104 205 306]]

# Example 3: Column added to each column
# Build a NumPy array from Python values
column = np.array([[10], [20]])
# The operation is applied element by element
print(table + column)
# Expected output:
# [[11 12 13]
#  [24 25 26]]
