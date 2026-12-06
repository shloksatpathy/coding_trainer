**Learn · set::insert returns a flag**

`s.insert(x)` returns a pair; its `.second` is `true` when `x` was new and `false` when it was already there. (`s.count(x)` tests without adding.)

```cpp
std::set<int> s;
for (int x : v) {
    if (!s.insert(x).second) {
        std::cout << "repeat " << x << "\n";
        break;
    }
}
```
