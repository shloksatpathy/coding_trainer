#include <stdio.h>

int main(void) {
    int n, a[100];
    scanf("%d", &n);
    long long sum = 0;
    int best = 0;
    for (int i = 0; i < n; i++) {
        scanf("%d", &a[i]);
        sum += a[i];
        if (a[i] > a[best]) best = i;
    }
    printf("max %d at %d\n", a[best], best);
    printf("running");
    long long total = 0;
    for (int i = 0; i < n; i++) {
        total += a[i];
        printf(" %lld", total);
    }
    printf("\n");
    int above = 0;
    for (int i = 0; i < n; i++) {
        if ((long long)a[i] * n > sum) above++;
    }
    printf("above %d\n", above);
    return 0;
}
