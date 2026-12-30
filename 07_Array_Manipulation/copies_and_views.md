# Copying Arrays and Array Views

**Definition:** A view shares data with the original. A copy is independent.

**Why do we use it?** To avoid changing data by accident.

## Syntax

```python
a.copy()
a[1:3]
```

## Simple explanation

Basic slicing returns a view.

## Examples

### Example 1: A slice is a view

```python
original = np.array([1, 2, 3, 4])
part = original[:2]
part[0] = 50
print(original)
```

**Output:**

```text
[50  2  3  4]
```

### Example 2: A copy is separate

```python
safe = original.copy()
safe[1] = 99
print(original)
print(safe)
```

**Output:**

```text
[50  2  3  4]
[50 99  3  4]
```

### Example 3: Check shared memory

```python
print(np.shares_memory(original, part))
print(np.shares_memory(original, safe))
```

**Output:**

```text
True
False
```

## Common mistakes

- Assuming b = a makes a copy. It is the same array.

[Example file](examples/06_copies_and_views.py) · [Practice](practice_programs/06_copies_and_views.py)
