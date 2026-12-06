**Learn · fgets and strtok**

`scanf("%s")` stops at the first space; to read a whole line use `fgets(buf, size, stdin)`. `strtok(buf, " \n")` returns the first word, and `strtok(NULL, " \n")` the next ones, until it gives `NULL`. It cuts the buffer in place, so keep the words in an array of pointers.

```c
char line[256];
fgets(line, sizeof line, stdin);
char *words[100];
int n = 0;
for (char *w = strtok(line, " \n"); w != NULL; w = strtok(NULL, " \n")) {
    words[n++] = w;
}
printf("%d first=%s\n", n, words[0]);
```
