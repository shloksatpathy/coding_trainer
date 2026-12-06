**Learn · def**

`def name(parameters):` defines a function; `return` hands a value back. A function without `return` gives back `None`. Parameter types are optional hints (`v: int`, `-> int`) that Python does not enforce. The function must be defined before the line that calls it runs.

```python
def twice(v: int) -> int:
    return 2 * v

def shout(text, v):
    print(f"{text}! {v}")

shout("hey", twice(21))  # hey! 42
```
