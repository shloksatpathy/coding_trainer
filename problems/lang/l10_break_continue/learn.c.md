**Learn · reading in a loop, break, continue**

`while (scanf("%d", &x) == 1)` reads numbers until there are no more. `continue` jumps to the next round at once; `break` leaves the loop.

```c
int x, evens = 0;
while (scanf("%d", &x) == 1) {
    if (x == -1) break;       // stop marker
    if (x % 2 != 0) continue; // skip odd numbers
    evens++;
}
printf("%d\n", evens);
```

With `2 3 4 -1 6` it prints `2`.
