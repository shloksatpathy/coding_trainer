# L26 · Counting with a map

The first line has a number `n` (1 ≤ n ≤ 100); then come `n` words (lower-case, up to 20 letters; they may be spread over several lines). Print every different word once with how many times it appeared, as `<word> <count>`, in alphabetical order.

**Example**

Input (also in `in.txt`):
```
6
b a b c a b
```
Output:
```
a 2
b 3
c 1
```

**Focus:** a map (dictionary) from key to value, adding 1 to a count, going through the keys in sorted order.
