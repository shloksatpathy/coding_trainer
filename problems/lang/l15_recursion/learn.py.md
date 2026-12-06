**Learn · recursion**

A recursive function calls itself on a smaller input and stops at a *base case* that it answers directly. Without a base case it never ends (Python stops it with `RecursionError` after about 1000 calls).

```python
def power(base, e):
    if e == 0:                       # base case
        return 1
    return base * power(base, e - 1) # smaller problem

# power(2, 10) is 1024
```
