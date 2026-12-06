**Learn · std::string grows**

`+=` appends to a `std::string`. `std::reverse(first, last)` from `<algorithm>` reverses a range in place; a string's range is `s.begin(), s.end()`.

```cpp
std::string out;
for (int i = 0; i < 3; i++) {
    if (i > 0) out += "+";
    out += "ab";
}
std::cout << out << "\n";       // ab+ab+ab

std::string s = "stop";
std::reverse(s.begin(), s.end());
std::cout << s << "\n";         // pots
```
