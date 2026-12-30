# Installing and Importing NumPy

**Definition:** Installing downloads the library once; importing makes it available inside a program.

**Why do we use it?** Every NumPy program starts with the import.

## Syntax

```python
pip install numpy
import numpy as np
```

## Simple explanation

Run pip in the terminal, not inside Python. np is the usual short name.

## Examples

### Example 1: Import with the standard alias

```python
print(np.__name__)
```

**Output:**

```text
numpy
```

### Example 2: Check that the installed version is 2 or newer

```python
major = int(np.__version__.split(".")[0])
print(major >= 2)
```

**Output:**

```text
True
```

### Example 3: Use a NumPy function after importing

```python
print(np.sqrt(49))
```

**Output:**

```text
7.0
```

## Common mistakes

- Naming your own file numpy.py, which makes Python import your file instead of the library.

[Example file](examples/02_installing_and_importing.py) · [Practice](practice_programs/02_installing_and_importing.py)
