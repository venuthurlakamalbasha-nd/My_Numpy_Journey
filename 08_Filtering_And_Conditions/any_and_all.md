# np.any() and np.all()

**Definition:** any() is True if at least one value matches; all() if every value matches.

**Why do we use it?** Quick data checks.

## Syntax

```python
np.any(condition, axis=None)
np.all(condition, axis=None)
```

## Simple explanation

Use axis to check each row or column.

## Examples

### Example 1: Any

```python
stock = np.array([4, 0, 9])
print(np.any(stock == 0))
```

**Output:**

```text
True
```

### Example 2: All

```python
print(np.all(stock > 0))
```

**Output:**

```text
False
```

### Example 3: Check each row

```python
marks = np.array([[40, 50], [20, 90]])
print(np.all(marks >= 35, axis=1))
```

**Output:**

```text
[ True False]
```

## Common mistakes

- Using Python's any() on a 2D array, which raises an error.

[Example file](examples/04_any_and_all.py) · [Practice](practice_programs/04_any_and_all.py)
