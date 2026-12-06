#include <stdio.h>

int main(void) {
    char name[64];
    int n;
    double x;
    scanf("%63s %d %lf", name, &n, &x);
    printf("%-8s|%5d|%9.3f|\n", name, n, x);
    return 0;
}
