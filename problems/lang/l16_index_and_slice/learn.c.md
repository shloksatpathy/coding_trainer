**Learn · strings are char arrays**

A string is an array of `char` ending in `'\0'`; `s[0]` is the first character and `strlen(s)` (from `<string.h>`) the length. A character prints with `%c`. To print a middle part without copying, `%.*s` takes a length and then the text starting at a pointer such as `s + 1`.

```c
char s[64] = "planet";
int n = strlen(s);
printf("%c %c\n", s[0], s[n - 1]);       // p t
printf("%.*s\n", n - 2, s + 1);          // lane
```
