**Learn · arrays**

An array has a fixed size and a type: `int a[100]` holds 100 ints, indexed `0..99`. C does not check the index: reading `a[100]` is a bug that may not crash. Keep your own count `n` of how many items you actually use.

```c
int a[100], n = 3;
for (int i = 0; i < n; i++) scanf("%d", &a[i]);
for (int i = n - 1; i >= 0; i--) printf("%d ", a[i]);
printf("\n");
```
