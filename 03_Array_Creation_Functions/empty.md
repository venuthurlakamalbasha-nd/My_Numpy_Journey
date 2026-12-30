# np.empty()

**Definition:** Creates an array without setting its values.

**Why do we use it?** Slightly faster when you will overwrite every value.

## Syntax

```python
np.empty(shape, dtype=float)
```

## Simple explanation

The initial contents are whatever was in memory, so do not rely on them.

## Examples

### Example 1: Only the shape is predictable

```python
box = np.empty((2, 3))
print(box.shape)
```

**Output:**

```text
(2, 3)
```

### Example 2: Fill before using

```python
box[:] = 7
print(box)
```

**Output:**

```text
[[7. 7. 7.]
 [7. 7. 7.]]
```

### Example 3: Fill with a loop

```python
squares = np.empty(5, dtype=int)
for i in range(5):
    squares[i] = i ** 2
print(squares)
```

**Output:**

```text
[ 0  1  4  9 16]
```

## Common mistakes

- Treating np.empty() as if it gave zeros.

[Example file](examples/03_empty.py) · [Practice](practice_programs/03_empty.py)
