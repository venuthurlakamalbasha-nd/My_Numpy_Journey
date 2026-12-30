# Accessing and Updating Elements

**Definition:** Assign to an index or slice to change values.

**Why do we use it?** To correct or transform data.

## Syntax

```python
array[index] = value
```

## Simple explanation

A single value can fill a whole slice.

## Examples

### Example 1: Update one value

```python
stock = np.array([5, 8, 0, 3])
stock[2] = 10
print(stock)
```

**Output:**

```text
[ 5  8 10  3]
```

### Example 2: Update a range

```python
stock[:2] = 100
print(stock)
```

**Output:**

```text
[100 100  10   3]
```

### Example 3: Update in 2D

```python
seats = np.zeros((2, 3), dtype=int)
seats[1, 2] = 1
seats[0] = 9
print(seats)
```

**Output:**

```text
[[9 9 9]
 [0 0 1]]
```

## Common mistakes

- Changing a slice and not expecting the original to change.

[Example file](examples/05_updating.py) · [Practice](practice_programs/05_updating.py)
