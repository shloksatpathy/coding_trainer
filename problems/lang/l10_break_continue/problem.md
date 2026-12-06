# L10 · break and continue

The input is whole numbers separated by spaces or line breaks, ending with `0`. Go through them in order:

- a negative number is skipped;
- a number greater than 100 stops the reading at once (it is not counted);
- the `0` also stops the reading.

Print `kept <how many numbers were counted> sum <their sum>`.

**Example**

Input (also in `in.txt`):
```
5 -2 7 0
```
Output:
```
kept 2 sum 12
```

**Focus:** `break` (leave the loop), `continue` (next round), and reading until a sentinel value.
