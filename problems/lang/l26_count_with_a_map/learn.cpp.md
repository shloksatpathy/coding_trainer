**Learn · std::map**

`std::map<std::string, int>` keeps its keys sorted. `m[key]` creates the entry with 0 if it is missing, so `m[key]++` counts. A range-for with a structured binding goes through it in key order.

```cpp
std::map<std::string, int> m;
m["pear"]++;
m["fig"]++;
m["pear"]++;
for (auto &[key, count] : m) {
    std::cout << key << " " << count << "\n";   // fig 1, then pear 2
}
```
