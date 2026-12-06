# L28 · Sets

The input has four parts: a number `n`, then `n` numbers (list A); a number `m`, then `m` numbers (list B). All numbers are from 0 to 999 and may repeat inside a list. Print three lines:

```
a <how many different numbers are in A>
both <how many different numbers are in A and in B>
either <how many different numbers are in A or in B (or both)>
```

**Example**

Input (also in `in.txt`):
```
5
1 2 2 3 4
4
3 4 4 9
```
Output:
```
a 4
both 2
either 5
```

**Focus:** a set (each value once), membership tests, intersection and union.
