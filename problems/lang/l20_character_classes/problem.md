# L20 · Character classes

The input is one line of text. Print two lines:

```
letters <L> digits <D> spaces <S> other <O>
<the text with every letter turned to upper case>
```

Letters are `a`–`z` and `A`–`Z`; `other` is everything that is not a letter, digit or space.

**Example**

Input (also in `in.txt`):
```
Hello, World 123!
```
Output:
```
letters 10 digits 3 spaces 2 other 2
HELLO, WORLD 123!
```

**Focus:** testing what kind of character you have, and changing case.
