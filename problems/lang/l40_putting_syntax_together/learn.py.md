**Learn · all the tools of Python**

You have the pieces: a `dict` of counts (L26), `input().split()` for a command (L22), `d.get(key, 0)` for a missing item (L27), `sorted(d)` for the order and `sum(d.values())` for the total. Put them together.

```python
stock = {}
stock["apple"] = stock.get("apple", 0) + 5
if stock.get("pear", 0) < 2:
    print("error: not enough pear")
```
