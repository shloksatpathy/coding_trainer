#include <stdio.h>

int main(void) {
    int n, a[100];
    scanf("%d", &n);
    int all_positive = 1, any_zero = 0;
    for (int i = 0; i < n; i++) {
        scanf("%d", &a[i]);
        if (a[i] <= 0) all_positive = 0;
        if (a[i] == 0) any_zero = 1;
    }
    for (int i = 0; i < n; i++) {
        printf("%d:%s%s", a[i], a[i] % 2 == 0 ? "even" : "odd", i < n - 1 ? " " : "\n");
    }
    printf("all positive: %s\n", all_positive ? "yes" : "no");
    printf("any zero: %s\n", any_zero ? "yes" : "no");
    return 0;
}
