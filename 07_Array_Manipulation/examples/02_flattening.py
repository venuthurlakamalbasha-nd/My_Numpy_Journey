"""Flattening: flatten() and ravel()

Turning any array into 1D.
"""

# Why do we use it?
# To loop over or plot all values.
#
# Syntax:
#     a.flatten()
#     a.ravel()
#
# Simple explanation:
# flatten() always copies; ravel() gives a view when it can.
#
# Common mistakes:
# - Editing a ravel() result and being surprised that the source changed.

import numpy as np

# Example 1: flatten copies
# Build a NumPy array from Python values
box = np.array([[1, 2], [3, 4]])
# Turn the array into one dimension
flat = box.flatten()
# Change the value at this position
flat[0] = 100
# Read by position; counting starts at 0
print(box[0, 0])
# Expected output:
# 1

# Example 2: ravel usually views
# Turn the array into one dimension
line = box.ravel()
# Change the value at this position
line[0] = 100
# Read by position; counting starts at 0
print(box[0, 0])
# Expected output:
# 100

# Example 3: Column by column
# Turn the array into one dimension
print(np.array([[1, 2], [3, 4]]).flatten(order="F"))
# Expected output:
# [1 3 2 4]
