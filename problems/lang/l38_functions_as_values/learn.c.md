**Learn · function pointers**

A function's name is its address. The type of a pointer to `int f(int)` is written `int (*op)(int)`. Assign it and call it like a function.

```c
int inc(int x) { return x + 1; }
int dec(int x) { return x - 1; }

int (*op)(int) = strcmp(name, "up") == 0 ? inc : dec;
printf("%d\n", op(10));   // 11 for "up"
```
