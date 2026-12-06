# L33 · Sorting records

The first line has a number `n` (1 ≤ n ≤ 100); then come `n` lines, each with a name (one word) and an age (whole number). Sort the people by age, youngest first; people of the same age go in alphabetical order of their names. Print each as `<name> <age>`.

**Example**

Input (also in `in.txt`):
```
4
carl 30
ann 25
bob 30
dee 19
```
Output:
```
dee 19
ann 25
bob 30
carl 30
```

**Focus:** a list of records, sorting by a field with a tie-break (a custom comparison or key).
