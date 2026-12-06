**Learn · qsort**

`qsort(array, count, size_of_one, compare)` (from `<stdlib.h>`) sorts in place. The compare function gets two pointers and returns negative, zero or positive. Write `(x > y) - (x < y)` to avoid overflow from subtracting. For the opposite order swap the two sides.

```c
int cmp_up(const void *p, const void *q) {
    int x = *(const int *)p, y = *(const int *)q;
    return (x > y) - (x < y);
}

// qsort(a, n, sizeof a[0], cmp_up);
```
