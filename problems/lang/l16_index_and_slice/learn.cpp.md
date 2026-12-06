**Learn · std::string**

`s[0]` is the first character, `s.size()` the length, `s.back()` the last character, and `s.substr(start, count)` cuts out a part.

```cpp
std::string s = "planet";
std::cout << s[0] << " " << s.back() << "\n";           // p t
std::cout << s.substr(1, s.size() - 2) << "\n";         // lane
```
