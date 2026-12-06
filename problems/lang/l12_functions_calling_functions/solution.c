#include <stdbool.h>
#include <stdio.h>

bool is_prime(int k) {
    if (k < 2) return false;
    for (int d = 2; d * d <= k; d++) {
        if (k % d == 0) return false;
    }
    return true;
}

int next_prime(int n) {
    int k = n + 1;
    while (!is_prime(k)) k++;
    return k;
}

int main(void) {
    int n;
    scanf("%d", &n);
    printf("%d\n", next_prime(n));
    return 0;
}
