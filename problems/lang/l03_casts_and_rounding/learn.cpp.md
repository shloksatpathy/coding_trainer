**Learn · casts and `<cmath>`**

`static_cast<long long>(x)` cuts the fraction off towards zero. `<cmath>` has `std::floor`, `std::ceil` and `std::llround` (nearest whole number); the first two return `double`, so cast them before printing.

```cpp
#include <cmath>
double v = -4.6;
std::cout << static_cast<long long>(v) << " " << static_cast<long long>(std::floor(v)) << " " << std::llround(v) << "\n";
```

This prints `-4 -5 -5`.
