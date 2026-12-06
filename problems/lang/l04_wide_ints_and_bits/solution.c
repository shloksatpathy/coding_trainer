#include <stdio.h>

int main(void) {
    long long n, k;
    scanf("%lld %lld", &n, &k);
    printf("square %lld\n", n * n);
    printf("shifted %lld\n", n << k);
    printf("and %lld\n", n & k);
    printf("or %lld\n", n | k);
    printf("xor %lld\n", n ^ k);
    printf("half %lld\n", n >> k);
    return 0;
}
