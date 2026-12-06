#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[32];
    int qty;
} Item;

Item items[100];
int size = 0;

int find(const char *name) {
    for (int i = 0; i < size; i++)
        if (strcmp(items[i].name, name) == 0) return i;
    return -1;
}

int by_name(const void *p, const void *q) {
    return strcmp(((const Item *)p)->name, ((const Item *)q)->name);
}

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        char cmd[16], name[32];
        int qty;
        scanf("%15s %31s %d", cmd, name, &qty);
        int at = find(name);
        if (strcmp(cmd, "add") == 0) {
            if (at < 0) {
                at = size++;
                strcpy(items[at].name, name);
                items[at].qty = 0;
            }
            items[at].qty += qty;
        } else if (at < 0 || items[at].qty < qty) {
            printf("error: not enough %s\n", name);
        } else {
            items[at].qty -= qty;
        }
    }
    qsort(items, size, sizeof items[0], by_name);
    int total = 0;
    for (int i = 0; i < size; i++) {
        total += items[i].qty;
        if (items[i].qty > 0) printf("%s %d\n", items[i].name, items[i].qty);
    }
    printf("total %d\n", total);
    return 0;
}
