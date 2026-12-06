**Learn · characters and char comparison**

A character in single quotes is one `char`, and `==` compares them. A range-for `for (char &c : s)` goes through a string and `&` lets you change each character in place. Read two characters with `std::cin >> a >> b` (it skips spaces and line breaks).

```cpp
std::string s = "a-b-c";
int dashes = 0;
for (char &c : s) {
    if (c == '-') {
        c = '_';
        dashes++;
    }
}
std::cout << s << " " << dashes << "\n";   // a_b_c 2
```
