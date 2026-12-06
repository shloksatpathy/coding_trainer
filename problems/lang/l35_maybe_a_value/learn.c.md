**Learn · a sentinel value**

C has no "maybe" type. A function that may find nothing returns a value that cannot be a real answer, usually `-1` for a position, and the caller checks it.

```c
int index_of_even(const int *a, int n) {
    for (int i = 0; i < n; i++)
        if (a[i] % 2 == 0) return i;
    return -1;                       // nothing found
}

// int i = index_of_even(a, n); if (i >= 0) ... else ...
```
