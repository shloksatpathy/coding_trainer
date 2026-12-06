**Learn · match**

`match` (Python 3.10+) compares a value against `case` patterns, top to bottom; `|` joins alternatives and `_` catches everything else. No `break` is needed.

```python
match n:
    case 1:
        print("one")
    case 2 | 3:
        print("two or three")
    case _:
        print("other")
```
