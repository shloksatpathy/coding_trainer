**Learn · returning a tuple**

`return x, y` returns a tuple and the caller can unpack it into two names.

```python
def sum_diff(a, b):
    return a + b, a - b

s, d = sum_diff(9, 4)
print(s, d)  # 13 5
```
