**Learn · building text in a buffer**

C has no string type that grows by itself: you make a big enough `char` array, empty it with `buf[0] = '\0'`, and append with `strcat` (from `<string.h>`). To reverse, swap characters from both ends.

```c
char buf[256] = "";
for (int i = 0; i < 3; i++) {
    if (i > 0) strcat(buf, "+");
    strcat(buf, "ab");
}
printf("%s\n", buf);            // ab+ab+ab

char s[] = "stop";
for (int i = 0, j = strlen(s) - 1; i < j; i++, j--) {
    char t = s[i]; s[i] = s[j]; s[j] = t;
}
printf("%s\n", s);              // pots
```
