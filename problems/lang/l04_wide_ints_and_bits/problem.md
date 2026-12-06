# L04 · 64-bit numbers and bit operators

The input is two whole numbers `n` (0 ≤ n ≤ 10^9) and `k` (0 ≤ k ≤ 30). Print six lines:

```
square <n*n>
shifted <n shifted left by k bits>
and <n AND k>
or <n OR k>
xor <n XOR k>
half <n shifted right by k bits>
```

`n*n` and the shifted value do not fit in 32 bits: use a 64-bit type.

**Example**

Input (also in `in.txt`):
```
5 3
```
Output:
```
square 25
shifted 40
and 1
or 7
xor 6
half 0
```

**Focus:** 64-bit integer types and the bit operators `& | ^ << >>`.
