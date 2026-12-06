**Learn · `long long` and bit operators**

`int` holds about ±2·10^9; `long long` is 64 bits. Make the variable `long long` *before* the multiplication, or the 32-bit result overflows first. The bit operators are `&` AND, `|` OR, `^` XOR, `<<` and `>>` shifts.

```cpp
long long m;
std::cin >> m;
std::cout << m * m << " " << (m << 4) << " " << (m & 6) << "\n";
```

With the input `3000000000` this prints `9000000000000000000 48000000000 0`.
