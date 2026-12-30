# np.full()

**Definition:** Creates an array filled with a value you choose.

**Why do we use it?** For default values.

## Syntax

```python
np.full(shape, fill_value, dtype=None)
```

## Simple explanation

The data type follows the fill value unless given.

## Examples

### Example 1: A row of sevens

```python
print(np.full(4, 7))
```

**Output:**

```text
[7 7 7 7]
```

### Example 2: A 2 by 3 table

```python
print(np.full((2, 3), 2.5))
```

**Output:**

```text
[[2.5 2.5 2.5]
 [2.5 2.5 2.5]]
```

### Example 3: Text values

```python
print(np.full(3, "NA"))
```

**Output:**

```text
['NA' 'NA' 'NA']
```

## Common mistakes

- Swapping the order of shape and fill value.

[Example file](examples/07_full.py) · [Practice](practice_programs/07_full.py)
