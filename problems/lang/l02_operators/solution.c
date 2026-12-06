#include <stdio.h>

int main(void) {
    int a, b;
    scanf("%d %d", &a, &b);
    printf("sum %d\n", a + b);
    printf("difference %d\n", a - b);
    printf("product %d\n", a * b);
    printf("quotient %d\n", a / b);
    printf("remainder %d\n", a % b);
    printf("ratio %.3f\n", (double)a / b);
    return 0;
}
