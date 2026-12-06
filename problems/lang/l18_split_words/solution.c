#include <stdio.h>
#include <string.h>

int main(void) {
    char line[1024];
    fgets(line, sizeof line, stdin);
    char *words[200];
    int n = 0;
    for (char *w = strtok(line, " \n"); w != NULL; w = strtok(NULL, " \n")) {
        words[n++] = w;
    }
    printf("%d\n", n);
    for (int i = n - 1; i >= 0; i--) {
        printf("%s%s", words[i], i > 0 ? " " : "\n");
    }
    return 0;
}
