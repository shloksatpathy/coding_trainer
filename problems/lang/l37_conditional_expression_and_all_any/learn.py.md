**Learn · `x if c else y`, all and any**

`a if cond else b` is an expression. `all(...)` and `any(...)` test a sequence of yes/no values, often written as a generator `x < 10 for x in a`.

```python
size = "big" if n > 9 else "small"
all_small = all(x < 10 for x in a)
any_big = any(x >= 10 for x in a)
print(size, "yes" if all_small else "no")
```
