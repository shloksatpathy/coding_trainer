**Learn · functions that take the struct**

C has no methods: write a normal function whose first parameter is the struct (or a pointer to it), and call it `area(r)`. `const` on a pointer parameter promises not to change it.

```c
typedef struct { int w, h; } Box;

int volume(const Box *b, int depth) {
    return b->w * b->h * depth;   // -> reads a field through a pointer
}

// Box b = {2, 3};  volume(&b, 4) is 24
```
