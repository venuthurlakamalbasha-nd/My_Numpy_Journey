# Addition, Subtraction, Multiplication, Division

**Definition:** Arithmetic on arrays happens element by element.

**Why do we use it?** No loop is needed.

## Syntax

```python
a + b
a - b
a * b
a / b
```

## Simple explanation

Arrays of the same shape pair up by position.

## Examples

### Example 1: Add and subtract

```python
a = np.array([10, 20, 30])
b = np.array([2, 4, 5])
print(a + b)
print(a - b)
```

**Output:**

```text
[12 24 35]
[ 8 16 25]
```

### Example 2: Multiply

```python
print(a * b)
```

**Output:**

```text
[ 20  80 150]
```

### Example 3: Divide

```python
print(a / b)
```

**Output:**

```text
[5. 5. 6.]
```

## Common mistakes

- Thinking * is matrix multiplication. Use @ for that.

[Example file](examples/01_basic_arithmetic.py) · [Practice](practice_programs/01_basic_arithmetic.py)
