# np.ones()

**Definition:** Creates an array filled with 1.

**Why do we use it?** For starting values and counters.

## Syntax

```python
np.ones(shape, dtype=float)
```

## Simple explanation

Multiply by a number to fill with that number.

## Examples

### Example 1: 1D ones

```python
print(np.ones(3))
```

**Output:**

```text
[1. 1. 1.]
```

### Example 2: 2D ones

```python
print(np.ones((2, 2), dtype=int))
```

**Output:**

```text
[[1 1]
 [1 1]]
```

### Example 3: Scale the ones

```python
print(np.ones(4, dtype=int) * 5)
```

**Output:**

```text
[5 5 5 5]
```

## Common mistakes

- Forgetting that the default type is float.

[Example file](examples/02_ones.py) · [Practice](practice_programs/02_ones.py)
