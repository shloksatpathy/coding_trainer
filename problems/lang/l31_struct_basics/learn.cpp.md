**Learn · struct**

A `struct` groups named fields. Create a value with `Size s{3, 4};` (in field order) and read or change fields with `.`. Fields can have default values: `int w = 0;`.

```cpp
struct Size {
    int w;
    int h;
};

Size s{3, 4};
s.h += 1;
std::cout << s.w * s.h << "\n";   // 15
```
