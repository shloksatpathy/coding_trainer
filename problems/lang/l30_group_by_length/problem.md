# L30 · Grouping with a map of lists

The first line has a number `n` (1 ≤ n ≤ 100); then come `n` words (up to 20 letters). Group the words by length. For every length that occurs, in increasing order, print `<length>: <its words in input order, separated by spaces>`.

**Example**

Input (also in `in.txt`):
```
6
cat house dog sun tree moon
```
Output:
```
3: cat dog sun
4: tree moon
5: house
```

**Focus:** a map whose values are lists, adding to the list for a key.
