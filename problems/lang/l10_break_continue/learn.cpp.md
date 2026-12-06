**Learn · reading in a loop, break, continue**

`while (std::cin >> x)` reads numbers until there are no more. `continue` jumps to the next round at once; `break` leaves the loop.

```cpp
int x, evens = 0;
while (std::cin >> x) {
    if (x == -1) break;       // stop marker
    if (x % 2 != 0) continue; // skip odd numbers
    evens++;
}
std::cout << evens << "\n";
```

With `2 3 4 -1 6` it prints `2`.
