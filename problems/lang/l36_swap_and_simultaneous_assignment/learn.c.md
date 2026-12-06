**Learn · temporary variable**

C has no way to assign two variables at once: use a temporary. When the new values depend on the old ones, compute them into temporaries *before* overwriting.

```c
long long a = 1, b = 2;
long long t = a;       // swap
a = b;
b = t;
long long next = a + b; // update a pair: (a, b) = (b, a + b)
a = b;
b = next;
```
