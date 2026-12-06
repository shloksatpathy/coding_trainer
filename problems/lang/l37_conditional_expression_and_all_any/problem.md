# L37 · Conditional expressions, all and any

The first line has a number `n` (1 ≤ n ≤ 100); then come `n` whole numbers. Print three lines:

```
<each number followed by :even or :odd, separated by spaces>
all positive: yes|no
any zero: yes|no
```

**Example**

Input (also in `in.txt`):
```
4
3 -2 0 8
```
Output:
```
3:odd -2:even 0:even 8:even
all positive: no
any zero: yes
```

**Focus:** choosing a value inside an expression (`?:`, `x if c else y`, `if` as an expression), and testing a whole list.
