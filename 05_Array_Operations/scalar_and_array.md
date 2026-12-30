# Scalar vs Array-to-Array Operations

**Definition:** A scalar is a single number. It applies to every element.

**Why do we use it?** Unit conversion, tax, discounts.

## Syntax

```python
array * scalar
array1 + array2
```

## Simple explanation

Array-to-array operations need compatible shapes.

## Examples

### Example 1: Scalar operation

```python
salary = np.array([20000, 30000, 40000])
print(salary * 1.10)
```

**Output:**

```text
[22000. 33000. 44000.]
```

### Example 2: Array operation

```python
bonus = np.array([1000, 2000, 3000])
print(salary + bonus)
```

**Output:**

```text
[21000 32000 43000]
```

### Example 3: Shape mismatch

```python
try:
    np.array([1, 2, 3]) + np.array([1, 2, 3, 4])
except ValueError:
    print("Shapes do not match")
```

**Output:**

```text
Shapes do not match
```

## Common mistakes

- Adding arrays of lengths 3 and 4, which raises ValueError.

[Example file](examples/03_scalar_and_array.py) · [Practice](practice_programs/03_scalar_and_array.py)
