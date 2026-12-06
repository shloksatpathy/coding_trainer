**Learn · references**

C++ passes copies too, unless the parameter is a *reference*: `int &p` is another name for the caller's variable, so assigning to it changes the original. The call looks normal.

```cpp
void min_max(int a, int b, int &lo, int &hi) {
    lo = a < b ? a : b;
    hi = a < b ? b : a;
}

int main() {
    int lo, hi;
    min_max(9, 4, lo, hi);
    std::cout << lo << " " << hi << "\n";  // 4 9
}
```
