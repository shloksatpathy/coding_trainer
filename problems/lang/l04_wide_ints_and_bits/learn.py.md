**Learn · big integers and bit operators**

Python integers never overflow, so no special type is needed. The bit operators are `&` AND, `|` OR, `^` XOR, `<<` and `>>` shifts.

```python
m = int(input())
print(m * m, m << 4, m & 6)
```

With the input `3000000000` this prints `9000000000000000000 48000000000 0`.
