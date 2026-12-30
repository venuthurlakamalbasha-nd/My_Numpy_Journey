# What is NumPy?

**Definition:** NumPy (Numerical Python) is a Python library for fast calculations on arrays of numbers. Numerical computing means solving problems with numbers using a computer.

**Why do we use it?** It is fast, needs less code than loops, and is the base of pandas, SciPy and scikit-learn. Features include the ndarray object, element-wise maths, broadcasting, statistics and random numbers.

## Syntax

```python
import numpy as np
```

## Simple explanation

Data analysts use it for statistics, data scientists for preparing data, and machine learning engineers for matrices of features.

## Examples

### Example 1: Your first array

```python
numbers = np.array([10, 20, 30])
print(numbers)
print(type(numbers).__name__)
```

**Output:**

```text
[10 20 30]
ndarray
```

### Example 2: Work on all values at once

```python
prices = np.array([100, 250, 400])
print(prices * 2)
```

**Output:**

```text
[200 500 800]
```

### Example 3: A quick statistic

```python
temperatures = np.array([28.5, 30.0, 31.5])
print(temperatures.mean())
```

**Output:**

```text
30.0
```

## Common mistakes

- Thinking NumPy is part of standard Python. It must be installed.

[Example file](examples/01_what_is_numpy.py) · [Practice](practice_programs/01_what_is_numpy.py)
