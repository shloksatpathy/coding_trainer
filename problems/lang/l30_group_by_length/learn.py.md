**Learn · dict of lists**

`d.setdefault(key, [])` returns the list stored for the key, creating an empty one first if needed, so `d.setdefault(k, []).append(x)` groups. `sorted(d)` gives the keys in increasing order.

```python
d = {}
d.setdefault(4, []).append("moon")
d.setdefault(4, []).append("tree")
for k in sorted(d):
    print(k, len(d[k]))     # 4 2
```
