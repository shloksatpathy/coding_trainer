**Learn · variables, input and f-strings**

Python variables have no declared type: the value decides. `input()` returns a text line; `split()` cuts it into words; `int(...)` and `float(...)` convert text to numbers. An f-string `f"..."` puts values into `{}`, and `{x:.1f}` shows 1 decimal.

```python
city, year, rate = input().split()
print(f"{city} in {int(year)}: {float(rate):.1f}%")
```

With the input `Oslo 2024 3.26` this prints `Oslo in 2024: 3.3%`.
