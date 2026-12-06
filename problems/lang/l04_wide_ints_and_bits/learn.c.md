**Learn · `long long` and bit operators**

`int` holds about ±2·10^9; `long long` is 64 bits. Convert *before* a big operation (`(long long)n * n`), or the 32-bit result overflows first. Read and print it with `%lld`. The bit operators are `&` AND, `|` OR, `^` XOR, `<<` and `>>` shifts.

```c
long long m;
scanf("%lld", &m);
long long big = m * m;
printf("%lld %lld %lld\n", big, m << 4, m & 6);
```

With the input `3000000000` this prints `9000000000000000000 48000000000 0`.
