"""shape, size and itemsize

shape is the length of each dimension, size is the total number of elements,
itemsize is the bytes used by one element.
"""

# Why do we use it?
# To check data before calculating with it.
#
# Syntax:
#     array.shape
#     array.size
#     array.itemsize
#
# Simple explanation:
# These are attributes, so they have no brackets. size equals the product of
# shape.
#
# Common mistakes:
# - Writing array.shape() with brackets, which raises TypeError.

import numpy as np

# Example 1: Shape and size
# Build a NumPy array from Python values
data = np.array([[1, 2, 3], [4, 5, 6]])
# shape is the length of each dimension
print(data.shape)
# size counts elements; itemsize is bytes per element
print(data.size)
# Expected output:
# (2, 3)
# 6

# Example 2: Size of one item
# Build a NumPy array from Python values
small = np.array([1, 2], dtype=np.int32)
large = np.array([1, 2], dtype=np.int64)
# size counts elements; itemsize is bytes per element
print(small.itemsize, large.itemsize)
# Expected output:
# 4 8

# Example 3: Total memory in bytes
# size counts elements; itemsize is bytes per element
print(data.size * data.itemsize == data.nbytes)
# Expected output:
# True
