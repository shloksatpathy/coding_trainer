**Learn · set**

`set(list)` keeps each value once. `a & b` is the intersection, `a | b` the union, `a - b` the difference, `x in a` tests membership and `len(a)` counts.

```python
a = set([1, 2, 2, 3])
b = {3, 4}
print(len(a), len(a & b), len(a | b))   # 3 1 4
```
