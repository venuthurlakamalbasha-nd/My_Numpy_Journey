# Positive and Negative Indexing

**Definition:** An index is the position of an element. It starts at 0. Negative indexes count from the end.

**Why do we use it?** To read one value.

## Syntax

```python
array[index]
```

## Simple explanation

-1 is the last element.

## Examples

### Example 1: Positive index

```python
fruits = np.array(["apple", "banana", "mango", "grape"])
print(fruits[0])
print(fruits[2])
```

**Output:**

```text
apple
mango
```

### Example 2: Negative index

```python
print(fruits[-1])
print(fruits[-2])
```

**Output:**

```text
grape
mango
```

### Example 3: Several positions at once

```python
print(fruits[[0, 3]])
```

**Output:**

```text
['apple' 'grape']
```

## Common mistakes

- Using index 5 for the 5th element; it is index 4.

[Example file](examples/01_indexing.py) · [Practice](practice_programs/01_indexing.py)
