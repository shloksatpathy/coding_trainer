# L39 · Handling bad input

The first line has a number `n` (1 ≤ n ≤ 100); then come `n` words. A word is a valid whole number if it is an optional `+` or `-` followed only by digits. Add up the valid numbers (they fit in 64 bits) and count the words that are not valid. Print `sum <S> invalid <K>`.

**Example**

Input (also in `in.txt`):
```
5
12 abc -7 3.5 40
```
Output:
```
sum 45 invalid 2
```

**Focus:** converting text to a number when the text may be wrong: `try/except` (Python), `Result` (Rust), exceptions (C++), end-pointer check (C).
