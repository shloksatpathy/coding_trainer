#include <stdio.h>

int find_index(const int *a, int n, int target) {
    for (int i = 0; i < n; i++)
        if (a[i] == target) return i;
    return -1;
}

int main(void) {
    int n, a[100], target;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    scanf("%d", &target);
    int at = find_index(a, n, target);
    if (at >= 0) printf("found at %d\n", at);
    else printf("not found\n");
    return 0;
}
