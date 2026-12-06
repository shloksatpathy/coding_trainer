**Learn · yes/no results and order of definitions**

C has no separate boolean in old code; with `<stdbool.h>` you get `bool`, `true` and `false`. A function must be defined above its first call, or you write a *prototype* (the first line followed by `;`) at the top.

```c
#include <stdbool.h>

bool is_small(int v);          // prototype

int main(void) {
    printf("%d\n", is_small(3));  // 1
    return 0;
}

bool is_small(int v) {
    return v < 10;
}
```
