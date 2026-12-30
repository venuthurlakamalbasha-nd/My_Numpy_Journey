# np.random.rand()

**Definition:** Creates random decimals from 0 up to, but not including, 1.

**Why do we use it?** For sample data and simulations.

## Syntax

```python
np.random.rand(d0, d1, ...)
```

## Simple explanation

np.random.seed() makes the same numbers appear on every run.

## Examples

### Example 1: Three random numbers

```python
np.random.seed(42)
print(np.round(np.random.rand(3), 3))
```

**Output:**

```text
[0.375 0.951 0.732]
```

### Example 2: A 2 by 2 table

```python
print(np.round(np.random.rand(2, 2), 3))
```

**Output:**

```text
[[0.599 0.156]
 [0.156 0.058]]
```

### Example 3: Scale to the range 0 to 100

```python
print(np.round(np.random.rand(4) * 100, 1))
```

**Output:**

```text
[86.6 60.1 70.8  2.1]
```

## Common mistakes

- Passing a tuple. Write rand(2, 3), not rand((2, 3)).

[Example file](examples/08_random_rand.py) · [Practice](practice_programs/08_random_rand.py)
