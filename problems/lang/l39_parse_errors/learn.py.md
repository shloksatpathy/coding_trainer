**Learn · try / except**

`int(text)` raises `ValueError` when the text is not a whole number. Put the risky line in `try:` and the reaction in `except ValueError:`; the program goes on after it.

```python
try:
    v = int(word)
    print("ok:", v)
except ValueError:
    print("bad:", word)
```
