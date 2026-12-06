**Learn · vector as a stack**

`v.push_back(x)` adds at the end, `v.back()` is the last item, `v.pop_back()` removes it and `v.empty()` tells if there is nothing. Text compares with `==` on a `std::string`.

```cpp
std::string cmd;
std::vector<int> v;
std::cin >> cmd;
if (cmd == "push") {
    int x;
    std::cin >> x;
    v.push_back(x);
}
if (!v.empty()) std::cout << v.back() << "\n";
```
