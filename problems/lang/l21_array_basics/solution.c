#include <stdio.h>

int main(void) {
    int n, a[100];
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    int sum = 0, max = a[0];
    for (int i = n - 1; i >= 0; i--) {
        printf("%d%s", a[i], i > 0 ? " " : "\n");
    }
    for (int i = 0; i < n; i++) {
        sum += a[i];
        if (a[i] > max) max = a[i];
    }
    printf("sum %d\n", sum);
    printf("max %d\n", max);
    return 0;
}
