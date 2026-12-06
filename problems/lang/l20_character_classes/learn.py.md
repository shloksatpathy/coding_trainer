**Learn · str methods**

A character is just a string of length 1, with tests `c.isalpha()`, `c.isdigit()`, `c.isspace()`, `c.isupper()` and `.lower()` / `.upper()`, which also work on a whole string.

```python
s = "R2-d2"
up = sum(1 for c in s if c.isupper())
print(s.lower(), up)   # r2-d2 1
```
