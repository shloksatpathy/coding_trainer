**Learn · std::set**

`std::set<int>` holds each value once. `s.insert(x)` adds, `s.count(x)` is 1 if present, `s.size()` is how many. Intersection and union can be counted by testing members.

```cpp
std::set<int> s;
s.insert(7);
s.insert(7);
std::cout << s.size() << " " << s.count(7) << " " << s.count(8) << "\n";   // 1 1 0
```
