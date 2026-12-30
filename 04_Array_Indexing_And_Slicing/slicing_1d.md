# Slicing with Start, Stop and Step

**Definition:** Slicing takes a part of an array.

**Why do we use it?** To work with a range of values.

## Syntax

```python
array[start:stop:step]
```

## Simple explanation

stop is excluded. Missing parts mean from the beginning or to the end.

## Examples

### Example 1: Start and stop

```python
nums = np.arange(10, 101, 10)
print(nums[2:5])
```

**Output:**

```text
[30 40 50]
```

### Example 2: Missing start or stop

```python
print(nums[:3])
print(nums[7:])
```

**Output:**

```text
[10 20 30]
[ 80  90 100]
```

### Example 3: Step and reverse

```python
print(nums[::3])
print(nums[::-1])
```

**Output:**

```text
[ 10  40  70 100]
[100  90  80  70  60  50  40  30  20  10]
```

## Common mistakes

- Expecting the stop position to be included.

[Example file](examples/03_slicing_1d.py) · [Practice](practice_programs/03_slicing_1d.py)
