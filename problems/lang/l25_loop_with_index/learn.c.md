**Learn · index loops**

The classic `for (int i = 0; i < n; i++)` gives you the position `i` and `a[i]` the value. To remember the best so far, keep both its value and its position and update them when you find a better one.

```c
int best = 0;                       // position of the smallest so far
for (int i = 1; i < n; i++) {
    if (a[i] < a[best]) best = i;
}
printf("%d at %d\n", a[best], best);
```
