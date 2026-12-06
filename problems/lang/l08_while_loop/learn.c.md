**Learn · while**

`while (condition) { ... }` repeats the body as long as the condition is true. Something inside must change the condition, or it never stops. `x += 2`, `x -= 1`, `x *= 3`, `x /= 2`, `x++` are short forms of updating `x`.

```c
long long x = 100;
int count = 0;
while (x > 1) {
    x /= 3;
    count++;
}
printf("%d\n", count);
```

This prints `4`.
