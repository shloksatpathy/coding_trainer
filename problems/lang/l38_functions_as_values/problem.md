# L38 · Functions as values

The first line is one of the words `double`, `square` or `negate`. The second line has a number `n` (1 ≤ n ≤ 100); then come `n` whole numbers. Apply the chosen operation to every number and print the results separated by spaces.

- `double`: `x * 2`
- `square`: `x * x`
- `negate`: `-x`

Choose the operation **once**, store it in a variable, and then use that variable in the loop.

**Example**

Input (also in `in.txt`):
```
square
4
1 2 3 4
```
Output:
```
1 4 9 16
```

**Focus:** a function stored in a variable: function pointer (C), lambda / `std::function` (C++), lambda (Python), closure / `fn` pointer (Rust).
