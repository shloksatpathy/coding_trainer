**Learn · returning a `std::pair`**

`std::pair<int, int>` (from `<utility>`) holds two values; `std::make_pair(x, y)` or `{x, y}` creates one and `.first` / `.second` read them. C++17 can unpack it: `auto [s, d] = sum_diff(9, 4);`.

```cpp
std::pair<int, int> sum_diff(int a, int b) {
    return {a + b, a - b};
}

// auto [s, d] = sum_diff(9, 4);  s is 13, d is 5
```
