# Boolean Indexing and Conditional Filtering

**Definition:** Using True/False values to select elements.

**Why do we use it?** To get only the rows you need.

## Syntax

```python
array[condition]
array[(c1) & (c2)]
```

## Simple explanation

Use & for and, | for or, ~ for not, with brackets around each condition.

## Examples

### Example 1: One condition

```python
prices = np.array([50, 500, 150, 900])
print(prices[prices > 100])
```

**Output:**

```text
[500 150 900]
```

### Example 2: Two conditions

```python
print(prices[(prices > 100) & (prices < 600)])
```

**Output:**

```text
[500 150]
```

### Example 3: Either or not

```python
print(prices[(prices < 100) | (prices > 800)])
print(prices[~(prices > 100)])
```

**Output:**

```text
[ 50 900]
[50]
```

## Common mistakes

- Writing "and" instead of &.

[Example file](examples/02_boolean_indexing.py) · [Practice](practice_programs/02_boolean_indexing.py)
