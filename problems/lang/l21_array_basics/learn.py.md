**Learn · lists**

A list is written `[1, 2, 3]`, indexed from 0, and knows its `len(a)`. `a[-1]` is the last item; `a[::-1]` is the list backwards; `sum(a)`, `max(a)` and `min(a)` work on it. `for x in a:` goes through the items.

```python
n = int(input())
a = list(map(int, input().split()))
print(*a[::-1])
```
