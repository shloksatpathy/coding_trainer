**Learn · a counter + array as a stack**

C has no growable list: keep an array and a counter `size`. Push is `a[size++] = x`, the top is `a[size - 1]`, pop is `size--`. Read a word with `scanf("%s", cmd)` and compare text with `strcmp(a, b) == 0` (from `<string.h>`), never with `==`.

```c
char cmd[16];
int a[1000], size = 0, x;
scanf("%15s", cmd);
if (strcmp(cmd, "push") == 0) {
    scanf("%d", &x);
    a[size++] = x;
}
```
