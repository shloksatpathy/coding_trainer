#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[32];
    int age;
} Person;

int by_age_then_name(const void *p, const void *q) {
    const Person *a = p, *b = q;
    if (a->age != b->age) return (a->age > b->age) - (a->age < b->age);
    return strcmp(a->name, b->name);
}

int main(void) {
    int n;
    Person people[100];
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%31s %d", people[i].name, &people[i].age);
    qsort(people, n, sizeof people[0], by_age_then_name);
    for (int i = 0; i < n; i++) printf("%s %d\n", people[i].name, people[i].age);
    return 0;
}
