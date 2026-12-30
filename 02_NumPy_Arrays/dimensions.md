# 1D, 2D and 3D Arrays and ndim

**Definition:** The number of dimensions (axes) is given by ndim. 1D is a line, 2D a table, 3D a stack of tables.

**Why do we use it?** Data comes in different forms: a list of marks, a spreadsheet, an image.

## Syntax

```python
array.ndim
```

## Simple explanation

Count the opening square brackets at the start to guess the dimensions.

## Examples

### Example 1: One dimension

```python
one_d = np.array([1, 2, 3])
print(one_d.ndim)
```

**Output:**

```text
1
```

### Example 2: Two dimensions

```python
two_d = np.array([[1, 2, 3], [4, 5, 6]])
print(two_d)
print(two_d.ndim)
```

**Output:**

```text
[[1 2 3]
 [4 5 6]]
2
```

### Example 3: Three dimensions

```python
three_d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print(three_d)
print(three_d.ndim)
```

**Output:**

```text
[[[1 2]
  [3 4]]

 [[5 6]
  [7 8]]]
3
```

## Common mistakes

- Giving rows of different lengths, which raises an error.

[Example file](examples/02_dimensions.py) · [Practice](practice_programs/02_dimensions.py)
