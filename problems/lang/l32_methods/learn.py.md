**Learn · methods**

A method is a function inside a `class` whose first parameter is `self`, the value it was called on. `__init__` sets up the fields. Call it with a dot: `b.volume(4)`.

```python
class Box:
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def volume(self, depth):
        return self.w * self.h * depth

b = Box(2, 3)
print(b.volume(4))   # 24
```
