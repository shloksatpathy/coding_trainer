# L19 · Replacing characters

The input has two lines. Line 1 is a text (it may contain spaces). Line 2 has two characters `a` and `b` separated by a space. Print the text with every `a` replaced by `b`, then a line `count <how many characters were replaced>`.

**Example**

Input (also in `in.txt`):
```
hello world
o 0
```
Output:
```
hell0 w0rld
count 2
```

**Focus:** going through a string character by character, comparing characters, building a changed copy.
