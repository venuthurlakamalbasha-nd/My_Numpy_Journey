# Broadcasting Basics

**Definition:** Broadcasting lets NumPy combine arrays of different but compatible shapes.

**Why do we use it?** Avoids writing loops or copying data.

## Syntax

```python
table + row
```

## Simple explanation

Compare shapes from the right. Each pair must be equal or 1.

## Examples

### Example 1: Scalar with a table

```python
table = np.array([[1, 2, 3], [4, 5, 6]])
print(table + 10)
```

**Output:**

```text
[[11 12 13]
 [14 15 16]]
```

### Example 2: Row added to each row

```python
print(table + np.array([100, 200, 300]))
```

**Output:**

```text
[[101 202 303]
 [104 205 306]]
```

### Example 3: Column added to each column

```python
column = np.array([[10], [20]])
print(table + column)
```

**Output:**

```text
[[11 12 13]
 [24 25 26]]
```

## Common mistakes

- Trying to add a length-2 row to a table with 3 columns.

[Example file](examples/04_broadcasting.py) · [Practice](practice_programs/04_broadcasting.py)
