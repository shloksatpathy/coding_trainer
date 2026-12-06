**Learn · std::vector**

`std::vector<int> v(n)` is a list of `n` ints, indexed `0..n-1`, and it knows its `v.size()`. `v.push_back(x)` adds one at the end. A range-for `for (int x : v)` goes through all items.

```cpp
int n = 3;
std::vector<int> v(n);
for (int i = 0; i < n; i++) std::cin >> v[i];
for (int i = n - 1; i >= 0; i--) std::cout << v[i] << " ";
std::cout << "\n";
```
