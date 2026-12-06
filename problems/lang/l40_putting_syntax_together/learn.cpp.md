**Learn · all the tools of C++**

You have the pieces: `std::map<std::string, int>` (L26) keeps the items sorted by name, `m.find` / `m[k]` read and write (L27), `std::cin >> word >> number` reads a command (L22), and `std::cout` prints (L05). Put them together.

```cpp
std::map<std::string, int> stock;
stock["apple"] += 5;
if (stock["pear"] < 2) std::cout << "error: not enough pear\n";
```
