**Learn · `in` on a set**

`x in s` tests membership, `s.add(x)` adds. Testing a set is fast, unlike testing a list. `for ... else` runs its `else` part only when the loop was not left by `break`.

```python
s = set()
for x in a:
    if x in s:
        print("repeat", x)
        break
    s.add(x)
else:
    print("none")
```
