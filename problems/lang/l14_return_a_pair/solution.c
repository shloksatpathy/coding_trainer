#include <stdio.h>

typedef struct {
    int lo;
    int hi;
} Pair;

Pair min_max(int a, int b, int c) {
    Pair r = {a, a};
    if (b < r.lo) r.lo = b;
    if (c < r.lo) r.lo = c;
    if (b > r.hi) r.hi = b;
    if (c > r.hi) r.hi = c;
    return r;
}

int main(void) {
    int a, b, c;
    scanf("%d %d %d", &a, &b, &c);
    Pair r = min_max(a, b, c);
    printf("min %d max %d\n", r.lo, r.hi);
    return 0;
}
