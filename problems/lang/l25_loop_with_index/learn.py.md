**Learn · enumerate**

`for i, x in enumerate(a):` gives the position and the value together. `itertools.accumulate(a)` gives the running totals, and `a.index(x)` the position of the first `x`.

```python
a = [4, 2, 7]
for i, x in enumerate(a):
    print(i, x)
print(a.index(min(a)))   # 1
```
