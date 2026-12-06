#include <stdio.h>

int main(void) {
    char name[64];
    int age;
    double height;
    scanf("%63s %d %lf", name, &age, &height);
    printf("%s is %d years old and %.2f m tall\n", name, age, height);
    return 0;
}
