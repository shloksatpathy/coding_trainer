**Learn · indexing and slicing**

`s[0]` is the first character, `s[-1]` the last, `len(s)` the length. A slice `s[a:b]` runs from `a` up to but not including `b`; leave a side out to go to the end; negative numbers count from the end.

```python
s = "planet"
print(s[0], s[-1])   # p t
print(s[1:-1])       # lane
```
