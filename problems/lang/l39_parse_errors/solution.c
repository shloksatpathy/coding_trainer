#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n;
    scanf("%d", &n);
    long long sum = 0;
    int invalid = 0;
    for (int i = 0; i < n; i++) {
        char word[64];
        scanf("%63s", word);
        char *end;
        long long v = strtoll(word, &end, 10);
        if (end == word || *end != '\0') invalid++;
        else sum += v;
    }
    printf("sum %lld invalid %d\n", sum, invalid);
    return 0;
}
