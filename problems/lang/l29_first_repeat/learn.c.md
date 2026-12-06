**Learn · seen flags**

With small values, an array of flags remembers what was seen. Check the flag first, then set it. `return` from `main` (or `break` out of the loop) as soon as the answer is known.

```c
int seen[1000] = {0};
for (int i = 0; i < n; i++) {
    if (seen[a[i]]) {
        printf("repeat %d\n", a[i]);
        break;
    }
    seen[a[i]] = 1;
}
```
