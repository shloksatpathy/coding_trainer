**Learn · vector of vectors**

`std::vector<std::vector<int>> g(r, std::vector<int>(c))` is `r` rows of `c` ints, read as `g[row][col]`. Use two nested `for` loops to go through it; the outer one picks the row. (A plain `int g[50][50]` array works too.)

```cpp
std::vector<std::vector<int>> g(2, std::vector<int>(3));
for (int i = 0; i < 2; i++)
    for (int j = 0; j < 3; j++)
        std::cin >> g[i][j];
std::cout << g[1][2] << "\n";   // the last number of a 2x3 input
```
