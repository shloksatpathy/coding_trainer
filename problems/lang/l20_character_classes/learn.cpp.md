**Learn · `<cctype>`**

`std::isalpha(c)`, `std::isdigit(c)`, `std::isspace(c)`, `std::isupper(c)` test a `char`; `std::toupper(c)` and `std::tolower(c)` change its case (they return an `int`, so cast back to `char`).

```cpp
std::string s = "R2-d2";
int up = 0;
for (char &c : s) {
    if (std::isupper(c)) up++;
    c = static_cast<char>(std::tolower(c));
}
std::cout << s << " " << up << "\n";   // r2-d2 1
```
