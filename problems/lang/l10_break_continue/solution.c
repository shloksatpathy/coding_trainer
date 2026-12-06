#include <stdio.h>

int main(void) {
    int x, kept = 0;
    long long sum = 0;
    while (scanf("%d", &x) == 1) {
        if (x == 0 || x > 100) break;
        if (x < 0) continue;
        kept++;
        sum += x;
    }
    printf("kept %d sum %lld\n", kept, sum);
    return 0;
}
