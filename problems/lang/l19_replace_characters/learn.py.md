**Learn · strings are immutable**

A Python string cannot be changed in place; `s.replace(old, new)` returns a new one, and `s.count(x)` counts occurrences. To go through it yourself, `for c in s:` gives one character at a time, and you build the result in a list or with `+=`.

```python
s = "a-b-c"
print(s.replace("-", "_"), s.count("-"))   # a_b_c 2

out = ""
for c in s:
    out += "_" if c == "-" else c
```
