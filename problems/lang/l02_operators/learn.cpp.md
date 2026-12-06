**Learn · operators and casts**

`+ - * / %` work on numbers. When both sides are `int`, `/` drops the fraction (`7 / 2` is `3`) and `%` is the remainder (`7 % 2` is `1`). To get a decimal result, turn one side into a `double` with `static_cast<double>(...)`.

```cpp
int x = 7, y = 2;
std::cout << x / y << " " << x % y << " " << std::fixed << std::setprecision(2) << static_cast<double>(x) / y << "\n";
```

This prints `3 1 3.50`.
