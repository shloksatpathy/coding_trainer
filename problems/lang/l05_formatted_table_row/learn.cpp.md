**Learn · `setw`, `left`, `right`**

`<iomanip>` has `std::setw(n)` (width of the next value only), `std::left` / `std::right` (alignment, which stays) and `std::fixed << std::setprecision(d)` (decimals, which stay).

```cpp
std::cout << "[" << std::left << std::setw(6) << "ab" << "][" << std::right << std::setw(4) << 42 << "]["
          << std::fixed << std::setprecision(1) << std::setw(7) << 3.14159 << "]\n";
```

This prints `[ab    ][  42][    3.1]`.
