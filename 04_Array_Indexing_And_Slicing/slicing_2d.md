# Slicing 2D Arrays

**Definition:** Rows and columns can be sliced together.

**Why do we use it?** To select a block of a table.

## Syntax

```python
array[row_slice, column_slice]
```

## Simple explanation

A colon alone means everything.

## Examples

### Example 1: Top-left block

```python
grid = np.arange(1, 17).reshape(4, 4)
print(grid[:2, :2])
```

**Output:**

```text
[[1 2]
 [5 6]]
```

### Example 2: Last two rows

```python
print(grid[-2:, :])
```

**Output:**

```text
[[ 9 10 11 12]
 [13 14 15 16]]
```

### Example 3: Alternate columns

```python
print(grid[:, ::2])
```

**Output:**

```text
[[ 1  3]
 [ 5  7]
 [ 9 11]
 [13 15]]
```

## Common mistakes

- Writing array[0:2][0:2], which slices rows twice.

[Example file](examples/04_slicing_2d.py) · [Practice](practice_programs/04_slicing_2d.py)
