**Learn · `int`, `round` and `math`**

`int(x)` cuts the fraction off towards zero. `round(x)` gives the nearest whole number. `math.floor` and `math.ceil` come from `import math`.

```python
import math
v = -4.6
print(int(v), math.floor(v), round(v))
```

This prints `-4 -5 -5`.
