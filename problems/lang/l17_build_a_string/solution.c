#include <stdio.h>
#include <string.h>

int main(void) {
    char w[64];
    int n;
    scanf("%63s %d", w, &n);
    char out[1024] = "";
    for (int i = 0; i < n; i++) {
        if (i > 0) strcat(out, "-");
        strcat(out, w);
    }
    printf("%s\n", out);
    for (int i = 0, j = strlen(w) - 1; i < j; i++, j--) {
        char t = w[i];
        w[i] = w[j];
        w[j] = t;
    }
    printf("%s\n", w);
    return 0;
}
