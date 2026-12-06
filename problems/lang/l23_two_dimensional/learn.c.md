**Learn · `int g[50][50]`**

A 2D array has two sizes: `int g[50][50]` is 50 rows of 50 ints, read as `g[row][col]`. Use two nested `for` loops to go through it; the outer one picks the row.

```c
int g[50][50];
for (int i = 0; i < 2; i++)
    for (int j = 0; j < 3; j++)
        scanf("%d", &g[i][j]);
printf("%d\n", g[1][2]);   // the last number of a 2x3 input
```
