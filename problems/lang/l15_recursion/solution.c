#include <stdio.h>

int fib(int n) {
    if (n < 2) return n;
    return fib(n - 1) + fib(n - 2);
}

int digit_sum(int m) {
    if (m == 0) return 0;
    return m % 10 + digit_sum(m / 10);
}

int main(void) {
    int n, m;
    scanf("%d %d", &n, &m);
    printf("fib %d\n", fib(n));
    printf("digits %d\n", digit_sum(m));
    return 0;
}
