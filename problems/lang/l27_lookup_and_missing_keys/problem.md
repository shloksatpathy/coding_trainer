# L27 · Looking up keys

The first line has a number `n` (1 ≤ n ≤ 100). The next `n` lines each have a word `key` and a whole number `value` (a key that appears twice keeps its **last** value). Then comes a line with a number `q`, then `q` lines each with one word. For every query word print its value, or `none` if the key is not there.

**Example**

Input (also in `in.txt`):
```
3
ann 31
bob 27
cy 45
4
bob
dan
ann
eve
```
Output:
```
27
none
31
none
```

**Focus:** storing and overwriting a value by key, checking that a key exists before using it.
