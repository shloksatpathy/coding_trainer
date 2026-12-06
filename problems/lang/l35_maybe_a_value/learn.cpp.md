**Learn · std::optional**

`std::optional<int>` (from `<optional>`, C++17) either holds an `int` or nothing (`std::nullopt`). Test it with `if (r)` or `r.has_value()` and read the value with `*r`.

```cpp
std::optional<int> index_of_even(const std::vector<int> &v) {
    for (int i = 0; i < (int)v.size(); i++)
        if (v[i] % 2 == 0) return i;
    return std::nullopt;
}

// auto r = index_of_even(v); if (r) std::cout << *r;
```
