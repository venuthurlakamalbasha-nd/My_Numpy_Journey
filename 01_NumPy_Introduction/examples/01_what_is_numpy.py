"""What is NumPy?

NumPy (Numerical Python) is a Python library for fast calculations on arrays
of numbers. Numerical computing means solving problems with numbers using a
computer.
"""

# Why do we use it?
# It is fast, needs less code than loops, and is the base of pandas, SciPy and
# scikit-learn. Features include the ndarray object, element-wise maths,
# broadcasting, statistics and random numbers.
#
# Syntax:
#     import numpy as np
#
# Simple explanation:
# Data analysts use it for statistics, data scientists for preparing data, and
# machine learning engineers for matrices of features.
#
# Common mistakes:
# - Thinking NumPy is part of standard Python. It must be installed.

import numpy as np

# Example 1: Your first array
# Build a NumPy array from Python values
numbers = np.array([10, 20, 30])
print(numbers)
print(type(numbers).__name__)
# Expected output:
# [10 20 30]
# ndarray

# Example 2: Work on all values at once
# Build a NumPy array from Python values
prices = np.array([100, 250, 400])
# The operation is applied element by element
print(prices * 2)
# Expected output:
# [200 500 800]

# Example 3: A quick statistic
# Build a NumPy array from Python values
temperatures = np.array([28.5, 30.0, 31.5])
# Mean: the total divided by the count
print(temperatures.mean())
# Expected output:
# 30.0
