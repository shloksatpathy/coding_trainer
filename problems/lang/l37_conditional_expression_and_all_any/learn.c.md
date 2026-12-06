**Learn · `?:` and flags**

`cond ? a : b` is an expression: it is `a` when the condition is true, otherwise `b`. C has no `all` / `any`: set a flag to 1 and clear it in a loop when a counter-example shows up.

```c
const char *size = n > 9 ? "big" : "small";

int all_small = 1;
for (int i = 0; i < count; i++)
    if (a[i] >= 10) all_small = 0;
printf("%s %s\n", size, all_small ? "yes" : "no");
```
