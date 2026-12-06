#include <stdio.h>
#include <string.h>

int main(void) {
    char s[256];
    fgets(s, sizeof s, stdin);
    s[strcspn(s, "\n")] = '\0';
    char a, b;
    scanf(" %c %c", &a, &b);
    int count = 0;
    for (int i = 0; s[i] != '\0'; i++) {
        if (s[i] == a) {
            s[i] = b;
            count++;
        }
    }
    printf("%s\n", s);
    printf("count %d\n", count);
    return 0;
}
