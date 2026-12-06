# L35 · A value that may be missing

The first line has a number `n` (1 ≤ n ≤ 100); then come `n` whole numbers, then a number `target`. Write a function `find_index(list, target)` that gives the position (from 0) of the first number equal to `target`, or "nothing" if there is none. Print `found at <position>` or `not found`.

**Example**

Input (also in `in.txt`):
```
5
4 8 15 16 23
15
```
Output:
```
found at 2
```

**Focus:** representing "no result": `Option` (Rust), `std::optional` (C++), `None` (Python), a special value (C).
