**Learn · find and count on a map**

`m[key]` would *create* a missing key, so to only look, use `m.find(key)` (it equals `m.end()` when missing) or `m.count(key)` (0 or 1). `m[key] = v` stores or overwrites. An `std::unordered_map` works the same, with no sorting.

```cpp
std::unordered_map<std::string, int> m;
m["bob"] = 27;
auto it = m.find("dan");
if (it == m.end()) std::cout << "none\n";
else std::cout << it->second << "\n";
```
