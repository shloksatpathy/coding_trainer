# L34 · Enums

A robot starts at position (0, 0) facing north. The first line has a number `n`; the next `n` lines are commands:

- `L`: turn 90° left; `R`: turn 90° right (no movement);
- `F k`: move `k` steps forward in the direction it faces.

North is `y` increasing, east is `x` increasing. Print `x y direction`, where the direction is `N`, `E`, `S` or `W`.

**Example**

Input (also in `in.txt`):
```
4
F 3
R
F 2
L
```
Output:
```
2 3 N
```

**Focus:** an `enum` for a fixed set of choices, and `switch` / `match` over it.
