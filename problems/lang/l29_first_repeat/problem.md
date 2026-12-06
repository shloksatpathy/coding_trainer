# L29 · First repeated value

The first line has a number `n` (1 ≤ n ≤ 100); then come `n` numbers from 0 to 999. Print the first number (reading left to right) that has already appeared earlier in the list. Print `none` if all the numbers are different.

**Example**

Input (also in `in.txt`):
```
6
4 7 1 7 4 9
```
Output:
```
7
```

**Focus:** "have I seen this before?" with a set, and leaving a loop early.
