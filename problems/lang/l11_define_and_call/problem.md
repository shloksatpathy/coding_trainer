# L11 · Define and call functions

The input is three whole numbers `x`, `lo` and `hi` (with `lo ≤ hi`). Write two functions and call them from the main part of the program:

- `clamp(x, lo, hi)` returns `x`, but at least `lo` and at most `hi`;
- `show(label, value)` prints one line `<label>: <value>` and returns nothing.

Print two lines with `show`: `input: <x>` and `clamped: <clamp(x, lo, hi)>`.

**Example**

Input (also in `in.txt`):
```
5 0 10
```
Output:
```
input: 5
clamped: 5
```

**Focus:** defining a function with typed parameters and a return type, a function that returns nothing, calling both.
