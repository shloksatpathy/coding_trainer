#include <stdio.h>

int main(void) {
    int n, x, seen[1000] = {0};
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        if (seen[x]) {
            printf("%d\n", x);
            return 0;
        }
        seen[x] = 1;
    }
    printf("none\n");
    return 0;
}
