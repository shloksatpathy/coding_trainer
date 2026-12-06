**Learn · std::swap**

`std::swap(a, b)` (from `<utility>`) swaps two variables. To update a pair from its old values, `std::tie(a, b) = std::make_pair(b, a + b);` (from `<tuple>`) assigns both at once, or just use a temporary.

```cpp
long long a = 1, b = 2;
std::swap(a, b);                          // a = 2, b = 1
std::tie(a, b) = std::make_pair(b, a + b); // a = 1, b = 3
```
