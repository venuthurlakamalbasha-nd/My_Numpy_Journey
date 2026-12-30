# np.round() and np.abs()

**Definition:** round() limits decimal places; abs() removes the minus sign.

**Why do we use it?** Clean reports and size of differences.

## Syntax

```python
np.round(a, decimals=0)
np.abs(a)
```

## Simple explanation

Halves go to the nearest even number: 2.5 becomes 2.

## Examples

### Example 1: Round to 2 places

```python
print(np.round(np.array([3.14159, 2.71828]), 2))
```

**Output:**

```text
[3.14 2.72]
```

### Example 2: Halves round to even

```python
print(np.round(np.array([0.5, 1.5, 2.5])))
```

**Output:**

```text
[0. 2. 2.]
```

### Example 3: Absolute differences

```python
actual = np.array([100, 200])
predicted = np.array([110, 180])
print(np.abs(actual - predicted))
```

**Output:**

```text
[10 20]
```

## Common mistakes

- Expecting 2.5 to round up to 3.

[Example file](examples/05_round_abs.py) · [Practice](practice_programs/05_round_abs.py)
