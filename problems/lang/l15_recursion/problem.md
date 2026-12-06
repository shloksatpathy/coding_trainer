# L15 · Recursion

The input is two whole numbers `n` (0 ≤ n ≤ 25) and `m` (0 ≤ m ≤ 10^9). Using **recursive** functions (functions that call themselves), print two lines:

```
fib <the n-th Fibonacci number>
digits <the sum of the decimal digits of m>
```

The Fibonacci numbers are `fib(0) = 0`, `fib(1) = 1`, `fib(k) = fib(k-1) + fib(k-2)`.

**Example**

Input (also in `in.txt`):
```
10 12345
```
Output:
```
fib 55
digits 15
```

**Focus:** a function that calls itself, with a base case.
