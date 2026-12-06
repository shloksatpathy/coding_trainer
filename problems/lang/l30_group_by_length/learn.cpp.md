**Learn · map of vectors**

`std::map<int, std::vector<std::string>> g;` then `g[len].push_back(w)` creates the list for a new key and appends. Going through a `std::map` gives increasing keys.

```cpp
std::map<int, std::vector<std::string>> g;
g[4].push_back("moon");
g[4].push_back("tree");
for (auto &[len, words] : g) {
    std::cout << len << ": " << words.size() << " words\n";   // 4: 2 words
}
```
