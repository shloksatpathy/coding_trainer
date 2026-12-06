**Learn · `<ctype.h>`**

`isalpha(c)`, `isdigit(c)`, `isspace(c)`, `isupper(c)` test a character and return non-zero for yes; `toupper(c)` and `tolower(c)` change case. All come from `<ctype.h>`.

```c
char s[] = "R2-d2";
int up = 0;
for (int i = 0; s[i] != '\0'; i++) {
    if (isupper(s[i])) up++;
    s[i] = tolower(s[i]);
}
printf("%s %d\n", s, up);   // r2-d2 1
```
