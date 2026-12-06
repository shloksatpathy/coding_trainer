**Learn · `?:`, all_of and any_of**

`cond ? a : b` is an expression. `std::all_of(first, last, test)` and `std::any_of(...)` (from `<algorithm>`) test a whole range with a lambda like `[](int x) { return x < 10; }`.

```cpp
std::string size = n > 9 ? "big" : "small";
bool all_small = std::all_of(v.begin(), v.end(), [](int x) { return x < 10; });
bool any_big = std::any_of(v.begin(), v.end(), [](int x) { return x >= 10; });
std::cout << size << " " << (all_small ? "yes" : "no") << "\n";
```
