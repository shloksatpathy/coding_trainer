**Learn · returning a struct**

A function can return only one thing, but that thing can be a `struct` with several fields. Declare it with `typedef struct { ... } Name;`, and read the fields with `.`.

```c
typedef struct {
    int sum;
    int diff;
} Pair;

Pair sum_diff(int a, int b) {
    Pair r = {a + b, a - b};
    return r;
}

// Pair r = sum_diff(9, 4);  r.sum is 13, r.diff is 5
```
