**Learn · functions are values**

A function (or a `lambda x: ...`) can be stored in a variable, in a list or in a dict, and called later.

```python
ops = {"up": lambda x: x + 1, "down": lambda x: x - 1}
op = ops["up"]
print(op(10))   # 11
```
