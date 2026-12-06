**Learn · functions**

A function is defined with its return type, name and typed parameters. `void` means it returns nothing. It must be defined (or declared) above the place that calls it.

```cpp
int twice(int v) {
    return 2 * v;
}

void shout(const std::string &text, int v) {
    std::cout << text << "! " << v << "\n";
}

int main() {
    shout("hey", twice(21));  // hey! 42
}
```
