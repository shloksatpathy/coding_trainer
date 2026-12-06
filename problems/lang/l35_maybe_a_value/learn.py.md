**Learn · None**

`None` is Python's "nothing". A function that finds nothing can return it (or just reach its end), and the caller tests with `is None` / `is not None`. (Zero is a real position, so don't test with `if r:`.)

```python
def index_of_even(a):
    for i, x in enumerate(a):
        if x % 2 == 0:
            return i
    return None

r = index_of_even([3, 5])
print("none" if r is None else r)   # none
```
