# L09 · Counted for loops

The input is three whole numbers `a`, `b` and `s` with `a ≤ b` and `s ≥ 1`. Print two lines:

1. the numbers `a, a+s, a+2s, …` that are ≤ `b`, separated by single spaces;
2. the numbers `b, b-s, b-2s, …` that are ≥ `a`, separated by single spaces.

**Example**

Input (also in `in.txt`):
```
1 10 3
```
Output:
```
1 4 7 10
10 7 4 1
```

**Focus:** counted `for` loops with a start, an end and a step, upwards and downwards.
