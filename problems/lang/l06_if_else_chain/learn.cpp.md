**Learn · if / else if / else**

The condition goes in parentheses, the body in braces. Conditions are checked top to bottom and only the first true branch runs. Compare with `== != < <= > >=`; combine with `&&` (and), `||` (or), `!` (not).

```cpp
if (t < 0) {
    std::cout << "freezing\n";
} else if (t < 20) {
    std::cout << "mild\n";
} else {
    std::cout << "warm\n";
}
```
