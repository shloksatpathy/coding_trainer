**Learn · operators and casts**

`+ - * / %` work on numbers. When both sides are `int`, `/` drops the fraction (`7 / 2` is `3`) and `%` is the remainder (`7 % 2` is `1`). To get a decimal result, turn one side into a `double` with a cast `(double)`.

```c
int x = 7, y = 2;
printf("%d %d %.2f\n", x / y, x % y, (double)x / y);
```

This prints `3 1 3.50`.
