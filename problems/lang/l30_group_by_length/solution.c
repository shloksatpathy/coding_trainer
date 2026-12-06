#include <stdio.h>
#include <string.h>

int main(void) {
    int n;
    char w[100][32];
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%31s", w[i]);
    for (int len = 1; len <= 20; len++) {
        int first = 1;
        for (int i = 0; i < n; i++) {
            if ((int)strlen(w[i]) != len) continue;
            if (first) printf("%d:", len);
            first = 0;
            printf(" %s", w[i]);
        }
        if (!first) printf("\n");
    }
    return 0;
}
