#include <stdio.h>
#include <stdlib.h>

int cmp_up(const void *p, const void *q) {
    int x = *(const int *)p, y = *(const int *)q;
    return (x > y) - (x < y);
}

int main(void) {
    int n, a[100];
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    qsort(a, n, sizeof a[0], cmp_up);
    for (int i = 0; i < n; i++) printf("%d%s", a[i], i < n - 1 ? " " : "\n");
    for (int i = n - 1; i >= 0; i--) printf("%d%s", a[i], i > 0 ? " " : "\n");
    return 0;
}
