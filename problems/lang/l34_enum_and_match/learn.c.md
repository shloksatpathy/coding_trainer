**Learn · enum**

An `enum` names a fixed set of choices (they are numbered from 0). A `switch` over an enum value reads clearly. Turning by taking `(d + 1) % 4` works because of the numbering.

```c
enum Season { WINTER, SPRING, SUMMER, AUTUMN };

enum Season next(enum Season s) {
    return (s + 1) % 4;
}

// switch (s) { case WINTER: ...; case SPRING: ...; }
```
