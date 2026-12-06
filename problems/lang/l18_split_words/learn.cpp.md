**Learn · getline and istringstream**

`std::cin >> word` stops at spaces; to read a whole line use `std::getline(std::cin, line)`. To take the words out of it, wrap it in an `std::istringstream` (from `<sstream>`) and read with `>>` until it fails; `>>` skips any number of spaces.

```cpp
std::string line, w;
std::getline(std::cin, line);
std::istringstream in(line);
std::vector<std::string> words;
while (in >> w) words.push_back(w);
std::cout << words.size() << " first=" << words[0] << "\n";
```
