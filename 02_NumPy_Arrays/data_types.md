# Array Data Types and dtype

**Definition:** dtype tells what kind of values an array stores, for example int64, float64, bool or text.

**Why do we use it?** The type affects memory use and results.

## Syntax

```python
array.dtype
array.astype(new_type)
```

## Simple explanation

astype() returns a new converted array.

## Examples

### Example 1: Common types

```python
print(np.array([1, 2]).dtype)
print(np.array([1.5, 2.0]).dtype)
print(np.array([True, False]).dtype)
```

**Output:**

```text
int64
float64
bool
```

### Example 2: Convert float to int

```python
heights = np.array([5.9, 6.1])
print(heights.astype(int))
```

**Output:**

```text
[5 6]
```

### Example 3: Decimal lost in an integer array

```python
counts = np.array([1, 2, 3])
counts[0] = 9.8
print(counts)
```

**Output:**

```text
[9 2 3]
```

## Common mistakes

- Putting a decimal into an integer array; the decimal part is dropped.

[Example file](examples/04_data_types.py) · [Practice](practice_programs/04_data_types.py)
