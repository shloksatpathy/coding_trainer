# L22 · A growable list used as a stack

The first line has a number `q`; then come `q` commands, one per line:

- `push x`: put the number `x` on top of the stack;
- `pop`: remove the top number and print it;
- `top`: print the top number without removing it.

When the stack is empty, `pop` and `top` print `empty`.

**Example**

Input (also in `in.txt`):
```
7
push 5
push 8
top
pop
pop
pop
top
```
Output:
```
8
8
5
empty
empty
```

**Focus:** adding to the end of a list, taking from the end, checking for empty, reading words and numbers mixed on a line.
