# np.arange()

**Definition:** Creates evenly spaced values using a step, like range().

**Why do we use it?** To make sequences.

## Syntax

```python
np.arange(start, stop, step)
```

## Simple explanation

The stop value is not included.

## Examples

### Example 1: Only stop

```python
print(np.arange(5))
```

**Output:**

```text
[0 1 2 3 4]
```

### Example 2: Start, stop and step

```python
print(np.arange(2, 11, 2))
```

**Output:**

```text
[ 2  4  6  8 10]
```

### Example 3: Counting down

```python
print(np.arange(5, 0, -1))
```

**Output:**

```text
[5 4 3 2 1]
```

## Common mistakes

- Expecting np.arange(1, 5) to include 5.

[Example file](examples/04_arange.py) · [Practice](practice_programs/04_arange.py)
