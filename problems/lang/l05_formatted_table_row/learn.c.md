**Learn · width and alignment in `printf`**

A number between `%` and the letter is the minimum width; text is right-aligned unless you add `-` (left-aligned). `%6.2f` is a decimal in 6 characters with 2 decimals.

```c
printf("[%-6s][%4d][%7.1f]\n", "ab", 42, 3.14159);
```

This prints `[ab    ][  42][    3.1]`.
