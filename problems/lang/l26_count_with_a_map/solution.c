#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int cmp(const void *a, const void *b) {
    return strcmp(a, b);
}

int main(void) {
    int n;
    char w[100][32];
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%31s", w[i]);
    qsort(w, n, sizeof w[0], cmp);
    for (int i = 0; i < n;) {
        int j = i;
        while (j < n && strcmp(w[j], w[i]) == 0) j++;
        printf("%s %d\n", w[i], j - i);
        i = j;
    }
    return 0;
}
