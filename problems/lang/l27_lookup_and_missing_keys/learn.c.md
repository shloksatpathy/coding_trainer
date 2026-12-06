**Learn · parallel arrays**

Without a map, keep two arrays side by side (keys and values) and a count. To find a key, loop and compare with `strcmp`; remember the position, or `-1` when it is not found.

```c
char keys[100][32];
int vals[100], size = 0;

int find(const char *k) {
    for (int i = 0; i < size; i++)
        if (strcmp(keys[i], k) == 0) return i;
    return -1;
}
// int i = find("bob"); if (i >= 0) printf("%d\n", vals[i]);
```
