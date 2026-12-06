#include <stdio.h>
#include <string.h>

int main(void) {
    char w[128];
    scanf("%127s", w);
    int n = strlen(w);
    printf("first %c\n", w[0]);
    printf("last %c\n", w[n - 1]);
    printf("middle %.*s\n", n - 2, w + 1);
    printf("length %d\n", n);
    return 0;
}
