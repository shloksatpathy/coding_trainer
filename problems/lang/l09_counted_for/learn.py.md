**Learn · for with range**

`range(start, stop, step)` counts from `start` up to but **not including** `stop`; a negative step counts down. `print(..., sep=",")` puts a separator between items, and `*` unpacks a list into separate arguments.

```python
print(*range(2, 12, 3), sep=",")
print(*range(11, 1, -3), sep=",")
```

This prints `2,5,8,11` and then `11,8,5,2`.
