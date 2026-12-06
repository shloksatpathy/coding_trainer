#include <stdio.h>
#include <string.h>

int main(void) {
    int q, a[1000], size = 0;
    scanf("%d", &q);
    for (int i = 0; i < q; i++) {
        char cmd[16];
        scanf("%15s", cmd);
        if (strcmp(cmd, "push") == 0) {
            int x;
            scanf("%d", &x);
            a[size++] = x;
        } else if (size == 0) {
            printf("empty\n");
        } else if (strcmp(cmd, "pop") == 0) {
            printf("%d\n", a[--size]);
        } else {
            printf("%d\n", a[size - 1]);
        }
    }
    return 0;
}
