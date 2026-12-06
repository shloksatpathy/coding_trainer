**Learn · for (start; condition; step)**

A `for` loop has three parts: where to start, when to keep going, how to step. Counting down uses `--` or `-=`. The last number is printed without a trailing space here by printing the separator *before* every item except the first.

```cpp
for (int i = 2; i <= 11; i += 3) {
    if (i != 2) std::cout << ",";
    std::cout << i;
}
std::cout << "\n";
```

This prints `2,5,8,11`.
