#include <stdio.h>

int main(void) {
    int n;
    long long x, y;
    scanf("%d %lld %lld", &n, &x, &y);
    long long a = 0, b = 1;
    for (int i = 0; i < n; i++) {
        long long next = a + b;
        a = b;
        b = next;
    }
    printf("fib %lld\n", a);
    long long t = x;
    x = y;
    y = t;
    printf("swapped %lld %lld\n", x, y);
    return 0;
}
