# NumPy Arrays vs Python Lists

**Definition:** A list can hold mixed types. A NumPy array holds values of one type in a compact block.

**Why do we use it?** Arrays use less memory and do maths much faster on large data.

## Syntax

```python
array = np.array(python_list)
```

## Simple explanation

Operators behave differently: + joins lists but adds arrays.

## Examples

### Example 1: Multiplication

```python
items = [1, 2, 3]
print(items * 2)
print(np.array(items) * 2)
```

**Output:**

```text
[1, 2, 3, 1, 2, 3]
[2 4 6]
```

### Example 2: Addition

```python
print([1, 2] + [3, 4])
print(np.array([1, 2]) + np.array([3, 4]))
```

**Output:**

```text
[1, 2, 3, 4]
[4 6]
```

### Example 3: Mixed types are converted to one type

```python
mixed = np.array([1, 2.5, 3])
print(mixed)
print(mixed.dtype)
```

**Output:**

```text
[1.  2.5 3. ]
float64
```

## Common mistakes

- Expecting list * 2 to double the values. It repeats the list.

[Example file](examples/03_numpy_vs_lists.py) · [Practice](practice_programs/03_numpy_vs_lists.py)
