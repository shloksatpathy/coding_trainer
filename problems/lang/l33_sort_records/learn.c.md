**Learn · qsort with a compare function**

`qsort` needs a compare function on two *records*. Compare the main field first; if it is equal, compare the tie-break field. `strcmp(a, b)` compares text and returns negative, zero or positive.

```c
typedef struct { char name[32]; int age; } Person;

int by_age_then_name(const void *p, const void *q) {
    const Person *a = p, *b = q;
    if (a->age != b->age) return (a->age > b->age) - (a->age < b->age);
    return strcmp(a->name, b->name);
}

// qsort(people, n, sizeof people[0], by_age_then_name);
```
