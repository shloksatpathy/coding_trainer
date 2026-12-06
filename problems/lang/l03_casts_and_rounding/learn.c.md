**Learn · casts and `<math.h>`**

A cast `(long long)x` cuts the fraction off towards zero. `<math.h>` has `floor`, `ceil` and `llround` (nearest whole number); they return `double` (`llround` returns `long long`), so cast the first two before printing with `%lld`.

```c
#include <math.h>
double v = -4.6;
printf("%lld %lld %lld\n", (long long)v, (long long)floor(v), llround(v));
```

This prints `-4 -5 -5`.
