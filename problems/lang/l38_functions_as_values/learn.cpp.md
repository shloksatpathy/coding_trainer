**Learn · lambdas and std::function**

A lambda `[](int x) { return x + 1; }` is a function without a name. `std::function<int(int)>` (from `<functional>`) is a variable that can hold any such function.

```cpp
std::function<int(int)> op;
if (name == "up") op = [](int x) { return x + 1; };
else op = [](int x) { return x - 1; };
std::cout << op(10) << "\n";   // 11 for "up"
```
