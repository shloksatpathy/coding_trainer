**Learn · all the tools of C**

You have the pieces: a `struct` for a record, an array with a counter (L22, L27), a `find` function (L27), `strcmp` / `scanf` for text (L22), `qsort` with a compare function on records (L33) and `printf` (L05). Put them together.

```c
typedef struct { char name[32]; int qty; } Item;
Item items[100];
int size = 0;
// find(name) -> index or -1;  qsort(items, size, sizeof items[0], by_name);
```
