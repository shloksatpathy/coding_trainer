**Learn · Enum**

`Enum` (from `enum`) names a fixed set of choices: `Season.WINTER`. Each has a `.value` and a `.name`, and `Season(1)` looks one up by value. `match` works on them too.

```python
from enum import Enum

class Season(Enum):
    WINTER = 0
    SPRING = 1
    SUMMER = 2
    AUTUMN = 3

def nxt(s):
    return Season((s.value + 1) % 4)

print(nxt(Season.AUTUMN).name)   # WINTER
```
