# L03 · Casts and rounding

The input is one decimal number `x` (never exactly halfway between two whole numbers). Print five lines:

```
truncated <x with the fraction cut off, towards zero>
rounded <x to the nearest whole number>
floor <the largest whole number <= x>
ceil <the smallest whole number >= x>
squared <x*x with 2 decimals>
```

**Example**

Input (also in `in.txt`):
```
3.7
```
Output:
```
truncated 3
rounded 4
floor 3
ceil 4
squared 13.69
```

**Focus:** converting a decimal to a whole number (cast) and the math functions for rounding.
