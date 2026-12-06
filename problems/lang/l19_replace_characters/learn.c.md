**Learn · characters and char comparison**

A character in single quotes is a number: `'a'` is one `char`, and `==` compares them. Go through a string until the end marker `'\0'`, and change it in place by assigning to `s[i]`. Read the 2nd line with `scanf(" %c %c", ...)`: the space before `%c` skips the line break.

```c
char s[] = "a-b-c";
int dashes = 0;
for (int i = 0; s[i] != '\0'; i++) {
    if (s[i] == '-') {
        s[i] = '_';
        dashes++;
    }
}
printf("%s %d\n", s, dashes);   // a_b_c 2
```
