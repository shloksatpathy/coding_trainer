#include <stdio.h>
#include <string.h>

int twice(int x) { return 2 * x; }
int square(int x) { return x * x; }
int negate(int x) { return -x; }

int main(void) {
    char name[16];
    int n;
    scanf("%15s %d", name, &n);
    int (*op)(int) = strcmp(name, "double") == 0 ? twice : strcmp(name, "square") == 0 ? square : negate;
    for (int i = 0; i < n; i++) {
        int x;
        scanf("%d", &x);
        printf("%d%s", op(x), i < n - 1 ? " " : "\n");
    }
    return 0;
}
