**Learn · tuple assignment**

The right side is evaluated completely before the left side is assigned, so `a, b = b, a` swaps and `a, b = b, a + b` steps a pair without a temporary.

```python
a, b = 1, 2
a, b = b, a      # a = 2, b = 1
a, b = b, a + b  # a = 1, b = 3
```
