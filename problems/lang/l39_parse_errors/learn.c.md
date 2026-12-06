**Learn · strtoll and the end pointer**

`strtoll(text, &end, 10)` (from `<stdlib.h>`) converts as many characters as it can and sets `end` to the first character it could not use. The whole word was a number only if `end` moved and now points at the final `'\0'`.

```c
char *end;
long long v = strtoll(word, &end, 10);
if (end == word || *end != '\0') {
    printf("bad: %s\n", word);   // nothing converted, or leftovers like "7x"
} else {
    printf("ok: %lld\n", v);
}
```
