**Learn · if / elif / else**

The condition ends with a colon and the body is indented (4 spaces). Conditions are checked top to bottom and only the first true branch runs. Compare with `== != < <= > >=`; combine with `and`, `or`, `not`.

```python
if t < 0:
    print("freezing")
elif t < 20:
    print("mild")
else:
    print("warm")
```
