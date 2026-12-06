# L40 · A small stock ledger

The first line has a number `n` (1 ≤ n ≤ 100); then come `n` commands, one per line:

- `add <item> <qty>`: add `qty` pieces of the item;
- `remove <item> <qty>`: remove `qty` pieces, but if there are fewer than `qty` (or the item is unknown), change nothing and print `error: not enough <item>`.

After all commands print one line `<item> <qty>` for every item with at least 1 piece left, in alphabetical order of the item, then `total <sum of all quantities>`.

**Example**

Input (also in `in.txt`):
```
6
add apple 5
add pear 2
remove apple 3
remove pear 5
add fig 1
remove fig 1
```
Output:
```
error: not enough pear
apple 2
pear 2
total 4
```

**Focus:** everything together: reading commands, a map or records, a check that can fail, sorting, printing a report.
