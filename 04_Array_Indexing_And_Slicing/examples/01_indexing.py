"""Positive and Negative Indexing

An index is the position of an element. It starts at 0. Negative indexes
count from the end.
"""

# Why do we use it?
# To read one value.
#
# Syntax:
#     array[index]
#
# Simple explanation:
# -1 is the last element.
#
# Common mistakes:
# - Using index 5 for the 5th element; it is index 4.

import numpy as np

# Example 1: Positive index
# Build a NumPy array from Python values
fruits = np.array(["apple", "banana", "mango", "grape"])
# Read by position; counting starts at 0
print(fruits[0])
print(fruits[2])
# Expected output:
# apple
# mango

# Example 2: Negative index
# Read by position; counting starts at 0
print(fruits[-1])
print(fruits[-2])
# Expected output:
# grape
# mango

# Example 3: Several positions at once
print(fruits[[0, 3]])
# Expected output:
# ['apple' 'grape']
