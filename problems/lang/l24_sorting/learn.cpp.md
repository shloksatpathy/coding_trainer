**Learn · std::sort**

`std::sort(v.begin(), v.end())` sorts ascending (from `<algorithm>`). Add a third argument for another order: `std::greater<int>()` (from `<functional>`) gives descending, and a lambda `[](int a, int b) { return a > b; }` says "a comes first if...".

```cpp
std::sort(v.begin(), v.end());
std::sort(v.begin(), v.end(), std::greater<int>());
```
