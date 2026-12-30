# Two-Dimensional Indexing

**Definition:** A 2D element is located by row and column.

**Why do we use it?** Tables are two-dimensional.

## Syntax

```python
array[row, column]
```

## Simple explanation

array[1] alone returns the whole second row.

## Examples

### Example 1: One element

```python
grid = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
print(grid[0, 1])
print(grid[2, -1])
```

**Output:**

```text
20
90
```

### Example 2: A full row

```python
print(grid[1])
```

**Output:**

```text
[40 50 60]
```

### Example 3: A full column

```python
print(grid[:, 2])
```

**Output:**

```text
[30 60 90]
```

## Common mistakes

- Mixing up the order: row comes first.

[Example file](examples/02_indexing_2d.py) · [Practice](practice_programs/02_indexing_2d.py)
