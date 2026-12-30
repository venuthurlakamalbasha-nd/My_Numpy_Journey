"""Program 7: Find array shape

Problem statement:
    Find rows and columns of a table.

Logic:
    shape returns (rows, columns).
"""

import numpy as np

# Create an array filled with zeros
rows, columns = np.zeros((5, 3)).shape
print("Rows:", rows)
print("Columns:", columns)

# Expected output:
# Rows: 5
# Columns: 3

# Explanation: shape returns (rows, columns). In the code: create an array
# filled with zeros.
