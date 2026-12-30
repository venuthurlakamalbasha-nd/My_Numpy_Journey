# np.zeros()

**Definition:** Creates an array filled with 0.

**Why do we use it?** To prepare space for results.

## Syntax

```python
np.zeros(shape, dtype=float)
```

## Simple explanation

Pass a number for 1D or a tuple for more dimensions.

## Examples

### Example 1: 1D zeros

```python
print(np.zeros(4))
```

**Output:**

```text
[0. 0. 0. 0.]
```

### Example 2: 2D zeros

```python
print(np.zeros((2, 3)))
```

**Output:**

```text
[[0. 0. 0.]
 [0. 0. 0.]]
```

### Example 3: Integer zeros

```python
print(np.zeros(3, dtype=int))
```

**Output:**

```text
[0 0 0]
```

## Common mistakes

- Writing np.zeros(2, 3); the shape must be a tuple: np.zeros((2, 3)).

[Example file](examples/01_zeros.py) · [Practice](practice_programs/01_zeros.py)
