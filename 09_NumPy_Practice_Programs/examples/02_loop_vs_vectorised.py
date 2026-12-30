"""Loop versus vectorised code

Square numbers with a loop, then with NumPy.
"""

import numpy as np

numbers = np.arange(1, 6)

squares = []
for number in numbers:
    squares.append(int(number) ** 2)
print(squares)

# The same work in one line
print(numbers ** 2)

# Expected output:
# [1, 4, 9, 16, 25]
# [ 1  4  9 16 25]
