**Learn · input and split**

`input()` reads a whole line (without the line break). `line.split()` with no argument cuts on any amount of spaces, ignoring spaces at the start and end, and gives a list. `words[::-1]` is the list backwards.

```python
line = input()
words = line.split()
print(len(words), "first=" + words[0])
print(" ".join(words[::-1]))
```
