#include <stdio.h>

int clamp(int x, int lo, int hi) {
    if (x < lo) return lo;
    if (x > hi) return hi;
    return x;
}

void show(const char *label, int value) {
    printf("%s: %d\n", label, value);
}

int main(void) {
    int x, lo, hi;
    scanf("%d %d %d", &x, &lo, &hi);
    show("input", x);
    show("clamped", clamp(x, lo, hi));
    return 0;
}
