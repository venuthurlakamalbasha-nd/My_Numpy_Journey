"""Practice programs: Array Data Types and dtype

Try each task yourself before reading the solution.
"""

import numpy as np

# Program 1: Convert text numbers "10", "20" to integers and add them.
# Build a NumPy array from Python values
text = np.array(["10", "20"])
# Convert to another data type
print(text.astype(int).sum())
# Expected output:
# 30
