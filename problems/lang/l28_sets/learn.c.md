**Learn · a flag array as a set**

C has no set. When the values are small (here 0–999), use an array of flags indexed by the value: `seen[v] = 1` adds `v`, and `seen[v]` tests it. Start from zero with `= {0}`.

```c
int seen[1000] = {0};
seen[7] = 1;
seen[7] = 1;                // adding twice changes nothing
int count = 0;
for (int v = 0; v < 1000; v++) count += seen[v];
printf("%d\n", count);      // 1
```
