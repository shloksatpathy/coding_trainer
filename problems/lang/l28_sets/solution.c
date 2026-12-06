#include <stdio.h>

int main(void) {
    int n, m, x;
    int inA[1000] = {0}, inB[1000] = {0};
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        inA[x] = 1;
    }
    scanf("%d", &m);
    for (int i = 0; i < m; i++) {
        scanf("%d", &x);
        inB[x] = 1;
    }
    int a = 0, both = 0, either = 0;
    for (int v = 0; v < 1000; v++) {
        a += inA[v];
        both += inA[v] && inB[v];
        either += inA[v] || inB[v];
    }
    printf("a %d\n", a);
    printf("both %d\n", both);
    printf("either %d\n", either);
    return 0;
}
