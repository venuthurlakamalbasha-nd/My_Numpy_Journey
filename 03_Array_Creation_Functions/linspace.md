# np.linspace()

**Definition:** Creates a chosen number of equally spaced values between two points.

**Why do we use it?** For chart axes and ranges.

## Syntax

```python
np.linspace(start, stop, num=50)
```

## Simple explanation

The stop value is included by default.

## Examples

### Example 1: Five points from 0 to 1

```python
print(np.linspace(0, 1, 5))
```

**Output:**

```text
[0.   0.25 0.5  0.75 1.  ]
```

### Example 2: Three points from 10 to 20

```python
print(np.linspace(10, 20, 3))
```

**Output:**

```text
[10. 15. 20.]
```

### Example 3: Exclude the end

```python
print(np.linspace(0, 10, 5, endpoint=False))
```

**Output:**

```text
[0. 2. 4. 6. 8.]
```

## Common mistakes

- Confusing num (how many values) with a step size.

[Example file](examples/05_linspace.py) · [Practice](practice_programs/05_linspace.py)
