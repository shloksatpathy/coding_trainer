**Learn · bool and order of definitions**

`bool` is a built-in type with `true` and `false`. A function must be defined above its first call, or you write a *prototype* (the first line followed by `;`) at the top.

```cpp
bool is_small(int v);          // prototype

int main() {
    std::cout << is_small(3) << "\n";  // 1
}

bool is_small(int v) {
    return v < 10;
}
```
