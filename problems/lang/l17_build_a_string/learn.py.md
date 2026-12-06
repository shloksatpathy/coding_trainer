**Learn · join, repeat and reverse**

`sep.join(list)` glues the strings of a list with `sep` between; `[x] * n` makes a list of `n` copies; `s[::-1]` is the string backwards (a slice with step -1). `s * n` repeats a string with nothing between.

```python
print("+".join(["ab"] * 3))     # ab+ab+ab
print("stop"[::-1])             # pots
```
