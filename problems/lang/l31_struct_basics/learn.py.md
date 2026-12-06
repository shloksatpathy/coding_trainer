**Learn · dataclass**

`@dataclass` (from `dataclasses`) turns a class with typed fields into a record: the constructor `Size(3, 4)` is made for you, and fields are read and changed with `.`. (A plain tuple `(3, 4)` or a dict also works for small cases.)

```python
from dataclasses import dataclass

@dataclass
class Size:
    w: int
    h: int

s = Size(3, 4)
s.h += 1
print(s.w * s.h)   # 15
```
