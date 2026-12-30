# np.reshape(), flatten() and np.transpose()

**Definition:** Functions that change the arrangement of values without changing them.

**Why do we use it?** Models and tools expect particular shapes.

## Syntax

```python
np.reshape(a, shape)
a.flatten()
np.transpose(a)
```

## Simple explanation

flatten() is an array method; there is no np.flatten() function.

## Examples

### Example 1: Reshape

```python
table = np.reshape(np.arange(6), (2, 3))
print(table)
```

**Output:**

```text
[[0 1 2]
 [3 4 5]]
```

### Example 2: Flatten

```python
print(table.flatten())
```

**Output:**

```text
[0 1 2 3 4 5]
```

### Example 3: Transpose

```python
print(np.transpose(table))
```

**Output:**

```text
[[0 3]
 [1 4]
 [2 5]]
```

## Common mistakes

- Calling np.flatten(a), which raises AttributeError.

[Example file](examples/08_shape_functions.py) · [Practice](practice_programs/08_shape_functions.py)
