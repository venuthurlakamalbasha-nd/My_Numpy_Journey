# np.random.randint()

**Definition:** Creates random whole numbers in a range.

**Why do we use it?** For test data such as marks or sales.

## Syntax

```python
np.random.randint(low, high=None, size=None)
```

## Simple explanation

high is not included.

## Examples

### Example 1: Ten digits

```python
np.random.seed(42)
print(np.random.randint(0, 10, size=10))
```

**Output:**

```text
[6 3 7 4 6 9 2 6 7 4]
```

### Example 2: Marks table

```python
print(np.random.randint(35, 101, size=(3, 4)))
```

**Output:**

```text
[[58 37 56 87]
 [36 64 72 36]
 [98 94 55 67]]
```

### Example 3: Dice rolls

```python
rolls = np.random.randint(1, 7, size=8)
print(rolls)
```

**Output:**

```text
[4 2 6 5 4 1 1 3]
```

## Common mistakes

- Using high=100 when 100 should be possible; use 101.

[Example file](examples/09_random_randint.py) · [Practice](practice_programs/09_random_randint.py)
