# shape, size and itemsize

**Definition:** shape is the length of each dimension, size is the total number of elements, itemsize is the bytes used by one element.

**Why do we use it?** To check data before calculating with it.

## Syntax

```python
array.shape
array.size
array.itemsize
```

## Simple explanation

These are attributes, so they have no brackets. size equals the product of shape.

## Examples

### Example 1: Shape and size

```python
data = np.array([[1, 2, 3], [4, 5, 6]])
print(data.shape)
print(data.size)
```

**Output:**

```text
(2, 3)
6
```

### Example 2: Size of one item

```python
small = np.array([1, 2], dtype=np.int32)
large = np.array([1, 2], dtype=np.int64)
print(small.itemsize, large.itemsize)
```

**Output:**

```text
4 8
```

### Example 3: Total memory in bytes

```python
print(data.size * data.itemsize == data.nbytes)
```

**Output:**

```text
True
```

## Common mistakes

- Writing array.shape() with brackets, which raises TypeError.

[Example file](examples/03_shape_size_itemsize.py) · [Practice](practice_programs/03_shape_size_itemsize.py)
