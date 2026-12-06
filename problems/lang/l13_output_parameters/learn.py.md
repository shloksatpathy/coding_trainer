**Learn · returning several values**

Python does not change the caller's numbers, so a function simply returns a tuple: `return x, y`. The caller unpacks it: `lo, hi = min_max(9, 4)`.

```python
def min_max(a, b):
    return min(a, b), max(a, b)

lo, hi = min_max(9, 4)
print(lo, hi)  # 4 9
```
