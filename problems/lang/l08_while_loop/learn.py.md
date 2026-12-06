**Learn · while**

`while condition:` repeats the indented body as long as the condition is true. Something inside must change the condition, or it never stops. `x += 2`, `x -= 1`, `x *= 3`, `x //= 2` are short forms of updating `x` (Python has no `x++`).

```python
x = 100
count = 0
while x > 1:
    x //= 3
    count += 1
print(count)
```

This prints `4`.
