"""Installing and Importing NumPy

Installing downloads the library once; importing makes it available inside a
program.
"""

# Why do we use it?
# Every NumPy program starts with the import.
#
# Syntax:
#     pip install numpy
#     import numpy as np
#
# Simple explanation:
# Run pip in the terminal, not inside Python. np is the usual short name.
#
# Common mistakes:
# - Naming your own file numpy.py, which makes Python import your file instead
# of the library.

import numpy as np

# Example 1: Import with the standard alias
print(np.__name__)
# Expected output:
# numpy

# Example 2: Check that the installed version is 2 or newer
major = int(np.__version__.split(".")[0])
# Comparing an array gives True/False for each element
print(major >= 2)
# Expected output:
# True

# Example 3: Use a NumPy function after importing
# Square root of each value
print(np.sqrt(49))
# Expected output:
# 7.0
