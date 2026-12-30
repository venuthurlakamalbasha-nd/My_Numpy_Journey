# Creating Arrays with np.array()

**Definition:** An array is a grid of values of the same type. np.array() builds one from a list or tuple.

**Why do we use it?** Almost all NumPy work starts with an array.

## Syntax

```python
np.array(object, dtype=None)
```

## Simple explanation

A list gives a 1D array; a list of lists gives a 2D array.

## Examples

### Example 1: From a list

```python
ages = np.array([21, 22, 23])
print(ages)
```

**Output:**

```text
[21 22 23]
```

### Example 2: From a tuple

```python
point = np.array((4, 5))
print(point)
```

**Output:**

```text
[4 5]
```

### Example 3: With a chosen data type

```python
amounts = np.array([1, 2, 3], dtype=float)
print(amounts)
```

**Output:**

```text
[1. 2. 3.]
```

## Common mistakes

- Writing np.array(1, 2, 3). The values must be inside one list.

[Example file](examples/01_creating_arrays.py) · [Practice](practice_programs/01_creating_arrays.py)
