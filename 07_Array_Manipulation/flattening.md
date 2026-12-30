# Flattening: flatten() and ravel()

**Definition:** Turning any array into 1D.

**Why do we use it?** To loop over or plot all values.

## Syntax

```python
a.flatten()
a.ravel()
```

## Simple explanation

flatten() always copies; ravel() gives a view when it can.

## Examples

### Example 1: flatten copies

```python
box = np.array([[1, 2], [3, 4]])
flat = box.flatten()
flat[0] = 100
print(box[0, 0])
```

**Output:**

```text
1
```

### Example 2: ravel usually views

```python
line = box.ravel()
line[0] = 100
print(box[0, 0])
```

**Output:**

```text
100
```

### Example 3: Column by column

```python
print(np.array([[1, 2], [3, 4]]).flatten(order="F"))
```

**Output:**

```text
[1 3 2 4]
```

## Common mistakes

- Editing a ravel() result and being surprised that the source changed.

[Example file](examples/02_flattening.py) · [Practice](practice_programs/02_flattening.py)
