# np.concatenate(), np.vstack(), np.hstack()

**Definition:** Functions that join arrays.

**Why do we use it?** To combine data from different sources.

## Syntax

```python
np.concatenate((a, b), axis=0)
np.vstack((a, b))
np.hstack((a, b))
```

## Simple explanation

vstack stacks on top; hstack places side by side.

## Examples

### Example 1: Concatenate

```python
first = np.array([1, 2])
second = np.array([3, 4])
print(np.concatenate((first, second)))
```

**Output:**

```text
[1 2 3 4]
```

### Example 2: Vertical stack

```python
print(np.vstack((first, second)))
```

**Output:**

```text
[[1 2]
 [3 4]]
```

### Example 3: Horizontal stack

```python
print(np.hstack((first, second)))
```

**Output:**

```text
[1 2 3 4]
```

## Common mistakes

- Passing arrays separately instead of inside a tuple.

[Example file](examples/07_joining_functions.py) · [Practice](practice_programs/07_joining_functions.py)
