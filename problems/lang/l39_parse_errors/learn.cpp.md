**Learn · exceptions**

`std::stoll(text, &used)` converts a prefix of the text, stores how many characters it used in `used`, and **throws** `std::invalid_argument` when it can convert nothing. Wrap the call in `try { ... } catch (...) { ... }`, and treat leftover characters (`used != text.size()`) as bad too.

```cpp
try {
    size_t used;
    long long v = std::stoll(word, &used);
    if (used != word.size()) throw std::invalid_argument("leftovers");
    std::cout << "ok: " << v << "\n";
} catch (const std::exception &) {
    std::cout << "bad: " << word << "\n";
}
```
