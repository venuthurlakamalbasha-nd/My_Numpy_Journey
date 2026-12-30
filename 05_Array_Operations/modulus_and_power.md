# Modulus and Power

**Definition:** % gives the remainder and ** raises to a power.

**Why do we use it?** To test divisibility and compute squares.

## Syntax

```python
a % n
a ** n
```

## Simple explanation

x % 2 == 0 means x is even.

## Examples

### Example 1: Remainder

```python
nums = np.arange(1, 7)
print(nums % 2)
```

**Output:**

```text
[1 0 1 0 1 0]
```

### Example 2: Power

```python
print(nums ** 2)
```

**Output:**

```text
[ 1  4  9 16 25 36]
```

### Example 3: Array to the power of array

```python
print(np.array([2, 3, 4]) ** np.array([3, 2, 1]))
```

**Output:**

```text
[8 9 4]
```

## Common mistakes

- Using ^ for power. It is a bitwise operator.

[Example file](examples/02_modulus_and_power.py) · [Practice](practice_programs/02_modulus_and_power.py)
