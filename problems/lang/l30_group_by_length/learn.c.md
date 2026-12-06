**Learn · loop over the possible keys**

Without a map, loop over every possible key (here lengths 1 to 20) and scan the whole array for the items with that key. It is slower than a map but short and clear for small inputs.

```c
for (int len = 1; len <= 20; len++) {
    for (int i = 0; i < n; i++) {
        if ((int)strlen(w[i]) == len) { /* w[i] belongs to group len */ }
    }
}
```
