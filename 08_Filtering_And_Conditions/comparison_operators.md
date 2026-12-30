# Comparison Operators

**Definition:** ==, !=, >, <, >= and <= compare each element and give True or False.

**Why do we use it?** They are the base of filtering.

## Syntax

```python
array > value
```

## Simple explanation

The result is a Boolean array.

## Examples

### Example 1: Greater than

```python
ages = np.array([15, 22, 18, 30])
print(ages > 18)
```

**Output:**

```text
[False  True False  True]
```

### Example 2: Equal and not equal

```python
print(ages == 18)
print(ages != 18)
```

**Output:**

```text
[False False  True False]
[ True  True False  True]
```

### Example 3: Count the matches

```python
print(np.sum(ages >= 18))
```

**Output:**

```text
3
```

## Common mistakes

- Using = instead of ==.

[Example file](examples/01_comparison_operators.py) · [Practice](practice_programs/01_comparison_operators.py)
