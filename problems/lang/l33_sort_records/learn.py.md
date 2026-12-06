**Learn · sort with key**

`key=` computes what to sort by for each item; a tuple key sorts by the first element, then the second, and so on.

```python
people = [("carl", 30), ("ann", 25)]
people.sort(key=lambda p: (p[1], p[0]))
print(people)   # [('ann', 25), ('carl', 30)]
```
