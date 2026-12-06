#include <stdio.h>
#include <string.h>

char keys[100][32];
int vals[100], size = 0;

int find(const char *k) {
    for (int i = 0; i < size; i++)
        if (strcmp(keys[i], k) == 0) return i;
    return -1;
}

int main(void) {
    int n, q;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        char k[32];
        int v;
        scanf("%31s %d", k, &v);
        int at = find(k);
        if (at < 0) {
            at = size++;
            strcpy(keys[at], k);
        }
        vals[at] = v;
    }
    scanf("%d", &q);
    for (int i = 0; i < q; i++) {
        char k[32];
        scanf("%31s", k);
        int at = find(k);
        if (at < 0) printf("none\n");
        else printf("%d\n", vals[at]);
    }
    return 0;
}
