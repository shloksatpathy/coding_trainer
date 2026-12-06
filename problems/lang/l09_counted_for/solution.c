#include <stdio.h>

int main(void) {
    int a, b, s;
    scanf("%d %d %d", &a, &b, &s);
    for (int i = a; i <= b; i += s) {
        if (i != a) printf(" ");
        printf("%d", i);
    }
    printf("\n");
    for (int i = b; i >= a; i -= s) {
        if (i != b) printf(" ");
        printf("%d", i);
    }
    printf("\n");
    return 0;
}
