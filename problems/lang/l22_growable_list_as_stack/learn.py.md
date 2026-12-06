**Learn · list as a stack**

`a.append(x)` adds at the end, `a[-1]` is the last item, `a.pop()` removes and returns it, and an empty list is falsy: `if not a:`. `line.split()` gives the words of a line; `parts[0]` is the command.

```python
a = []
parts = input().split()
if parts[0] == "push":
    a.append(int(parts[1]))
if a:
    print(a[-1])
```
