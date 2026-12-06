**Learn · no built-in map: sort and count runs**

C has no map. A common substitute: put the words in an array, sort it with `qsort` and `strcmp`, and then equal words sit next to each other, so you count runs of equal neighbours.

```c
char w[100][32];
int cmp(const void *a, const void *b) { return strcmp(a, b); }
// read n words into w[0..n-1], then:
qsort(w, n, sizeof w[0], cmp);
for (int i = 0; i < n; ) {
    int j = i;
    while (j < n && strcmp(w[j], w[i]) == 0) j++;
    printf("%s %d\n", w[i], j - i);
    i = j;
}
```
