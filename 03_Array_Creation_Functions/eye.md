# np.eye()

**Definition:** Creates a table with 1 on the diagonal and 0 elsewhere (identity matrix).

**Why do we use it?** Used in matrix calculations.

## Syntax

```python
np.eye(rows, cols=None, k=0, dtype=float)
```

## Simple explanation

k moves the diagonal up or down.

## Examples

### Example 1: 3 by 3 identity

```python
print(np.eye(3, dtype=int))
```

**Output:**

```text
[[1 0 0]
 [0 1 0]
 [0 0 1]]
```

### Example 2: Not square

```python
print(np.eye(2, 3, dtype=int))
```

**Output:**

```text
[[1 0 0]
 [0 1 0]]
```

### Example 3: Shifted diagonal

```python
print(np.eye(3, k=1, dtype=int))
```

**Output:**

```text
[[0 1 0]
 [0 0 1]
 [0 0 0]]
```

## Common mistakes

- Using np.ones() when an identity matrix is needed.

[Example file](examples/06_eye.py) · [Practice](practice_programs/06_eye.py)
