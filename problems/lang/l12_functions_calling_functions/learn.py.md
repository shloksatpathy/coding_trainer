**Learn · bool**

`True` and `False` are the yes/no values, and conditions like `v < 10` already give one. A function can call any function that is defined by the time the call *runs*. `all(...)` and `any(...)` test a whole sequence.

```python
def is_small(v):
    return v < 10

print(is_small(3))                        # True
print(all(is_small(v) for v in [1, 5]))   # True
```
