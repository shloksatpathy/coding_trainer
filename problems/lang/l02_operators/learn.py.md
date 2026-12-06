**Learn · operators**

`+ - * %` work as usual. Python has two divisions: `/` always gives a decimal (`7 / 2` is `3.5`) and `//` drops the fraction (`7 // 2` is `3`). `%` is the remainder.

```python
x, y = 7, 2
print(x // y, x % y, f"{x / y:.2f}")
```

This prints `3 1 3.50`.
