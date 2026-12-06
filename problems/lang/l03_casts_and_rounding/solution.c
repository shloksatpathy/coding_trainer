#include <math.h>
#include <stdio.h>

int main(void) {
    double x;
    scanf("%lf", &x);
    printf("truncated %lld\n", (long long)x);
    printf("rounded %lld\n", llround(x));
    printf("floor %lld\n", (long long)floor(x));
    printf("ceil %lld\n", (long long)ceil(x));
    printf("squared %.2f\n", x * x);
    return 0;
}
