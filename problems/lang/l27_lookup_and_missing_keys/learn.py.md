**Learn · key in dict**

`key in d` tells if a key exists, `d.get(key)` gives `None` when it is missing (or `d.get(key, default)`), and `d[key] = v` stores or overwrites. `d[key]` on a missing key raises `KeyError`.

```python
d = {"bob": 27}
print(d.get("dan"))       # None
print("bob" in d)         # True
```
