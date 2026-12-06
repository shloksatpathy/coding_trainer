**Learn · dict**

A `dict` maps keys to values. `d.get(key, 0)` gives the value or a default when the key is missing, `d[key] = value` stores it, and `sorted(d)` gives the keys in order. (`collections.Counter` does the counting for you.)

```python
d = {}
for w in ["pear", "fig", "pear"]:
    d[w] = d.get(w, 0) + 1
for key in sorted(d):
    print(key, d[key])      # fig 1, then pear 2
```
