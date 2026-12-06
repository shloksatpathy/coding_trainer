**Learn · struct**

A `struct` groups named fields. `typedef struct { ... } Name;` gives the type a short name. Create a value with `Name v = {a, b};` (in field order) and read or change fields with `.`.

```c
typedef struct {
    int w;
    int h;
} Size;

Size s = {3, 4};
s.h += 1;
printf("%d\n", s.w * s.h);   // 15
```
