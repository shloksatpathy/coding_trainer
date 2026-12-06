**Learn · pointers as output parameters**

C passes copies, so to let a function change the caller's variable you pass its address: `&x` at the call, `int *p` in the parameter, and `*p = ...` to store through it.

```c
void min_max(int a, int b, int *lo, int *hi) {
    *lo = a < b ? a : b;
    *hi = a < b ? b : a;
}

int main(void) {
    int lo, hi;
    min_max(9, 4, &lo, &hi);
    printf("%d %d\n", lo, hi);  // 4 9
    return 0;
}
```
