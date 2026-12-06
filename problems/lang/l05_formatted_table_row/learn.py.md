**Learn · format specs in f-strings**

After a colon in `{}` you can give an alignment (`<` left, `>` right), a width and for decimals `.2f`: `{x:>7.1f}` is a decimal right-aligned in 7 characters with 1 decimal.

```python
print(f"[{'ab':<6}][{42:>4}][{3.14159:>7.1f}]")
```

This prints `[ab    ][  42][    3.1]`.
