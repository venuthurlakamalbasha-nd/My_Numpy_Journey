# Joining Tables Along an Axis

**Definition:** Adding new rows or columns to a table.

**Why do we use it?** New records or new features arrive.

## Syntax

```python
np.concatenate((a, b), axis=1)
np.column_stack((x, y))
```

## Simple explanation

The other dimension must match.

## Examples

### Example 1: Add a row

```python
table = np.array([[1, 2], [3, 4]])
print(np.concatenate((table, [[5, 6]]), axis=0))
```

**Output:**

```text
[[1 2]
 [3 4]
 [5 6]]
```

### Example 2: Add a column

```python
print(np.concatenate((table, [[9], [9]]), axis=1))
```

**Output:**

```text
[[1 2 9]
 [3 4 9]]
```

### Example 3: Build columns from 1D arrays

```python
heights = np.array([150, 160])
weights = np.array([50, 60])
print(np.column_stack((heights, weights)))
```

**Output:**

```text
[[150  50]
 [160  60]]
```

## Common mistakes

- Adding a row with the wrong number of columns.

[Example file](examples/04_joining.py) · [Practice](practice_programs/04_joining.py)
