**Learn · list of lists**

A grid is a list of rows, each row a list; `g[row][col]` reads one cell. `[list(map(int, input().split())) for _ in range(r)]` reads `r` rows. `zip(*g)` turns columns into rows (the transpose), and `range(...)` with nested loops works too.

```python
g = [list(map(int, input().split())) for _ in range(2)]
print(g[1][2])   # the last number of a 2x3 input
```
