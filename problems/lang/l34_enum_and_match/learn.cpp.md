**Learn · enum class**

`enum class Season { Winter, Spring, Summer, Autumn };` names a fixed set of choices; use them as `Season::Winter`. They are numbered from 0, and `static_cast<int>(s)` gives the number. A `switch` over an enum class reads clearly.

```cpp
enum class Season { Winter, Spring, Summer, Autumn };

Season next(Season s) {
    return static_cast<Season>((static_cast<int>(s) + 1) % 4);
}
```
