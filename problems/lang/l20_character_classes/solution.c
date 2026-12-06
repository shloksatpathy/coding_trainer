#include <ctype.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    char s[256];
    fgets(s, sizeof s, stdin);
    s[strcspn(s, "\n")] = '\0';
    int letters = 0, digits = 0, spaces = 0, other = 0;
    for (int i = 0; s[i] != '\0'; i++) {
        if (isalpha(s[i])) letters++;
        else if (isdigit(s[i])) digits++;
        else if (s[i] == ' ') spaces++;
        else other++;
        s[i] = toupper(s[i]);
    }
    printf("letters %d digits %d spaces %d other %d\n", letters, digits, spaces, other);
    printf("%s\n", s);
    return 0;
}
