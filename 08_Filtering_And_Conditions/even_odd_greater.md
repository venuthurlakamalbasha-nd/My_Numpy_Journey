# Even, Odd and Greater-Than Filters

**Definition:** Common filters built with %, > and Boolean indexing.

**Why do we use it?** Frequent interview exercises.

## Syntax

```python
a[a % 2 == 0]
a[a % 2 != 0]
a[a > n]
```

## Simple explanation

The result is a new 1D array.

## Examples

### Example 1: Even numbers

```python
nums = np.arange(1, 13)
print(nums[nums % 2 == 0])
```

**Output:**

```text
[ 2  4  6  8 10 12]
```

### Example 2: Odd numbers

```python
print(nums[nums % 2 != 0])
```

**Output:**

```text
[ 1  3  5  7  9 11]
```

### Example 3: Greater than a given number

```python
limit = 8
print(nums[nums > limit])
```

**Output:**

```text
[ 9 10 11 12]
```

## Common mistakes

- Writing a % 2 == 0 without using it inside a[...].

[Example file](examples/05_even_odd_greater.py) · [Practice](practice_programs/05_even_odd_greater.py)
