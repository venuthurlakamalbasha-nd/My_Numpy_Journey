# np.mean() and np.median()

**Definition:** Mean is the average. Median is the middle value after sorting.

**Why do we use it?** Median is less affected by extreme values.

## Syntax

```python
np.mean(a, axis=None)
np.median(a, axis=None)
```

## Simple explanation

With an even count the median averages the two middle values.

## Examples

### Example 1: Mean and median

```python
pay = np.array([20, 22, 25, 24, 200])
print(np.mean(pay))
print(np.median(pay))
```

**Output:**

```text
58.2
24.0
```

### Example 2: Even number of values

```python
print(np.median(np.array([4, 1, 3, 2])))
```

**Output:**

```text
2.5
```

### Example 3: By column

```python
marks = np.array([[80, 90], [60, 70]])
print(np.mean(marks, axis=0))
```

**Output:**

```text
[70. 80.]
```

## Common mistakes

- Using the mean for data with large outliers.

[Example file](examples/02_mean_median.py) · [Practice](practice_programs/02_mean_median.py)
