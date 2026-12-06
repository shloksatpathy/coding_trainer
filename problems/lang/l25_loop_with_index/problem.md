# L25 · Looping with the index

The first line has a number `n` (1 ≤ n ≤ 100); then come `n` whole numbers. Print three lines:

```
max <largest> at <position of its first occurrence, counting from 0>
running <the running totals after each number, separated by spaces>
above <how many numbers are above the average>
```

A number is above the average when `number * n > sum`.

**Example**

Input (also in `in.txt`):
```
5
3 9 4 9 5
```
Output:
```
max 9 at 1
running 3 12 16 25 30
above 2
```

**Focus:** looping with the position as well as the value, keeping a running total, two passes over the same data.
