#include <stdio.h>

typedef struct {
    int w, h;
} Rect;

int area(const Rect *r) {
    return r->w * r->h;
}

int perimeter(const Rect *r) {
    return 2 * (r->w + r->h);
}

int is_square(const Rect *r) {
    return r->w == r->h;
}

int main(void) {
    Rect r;
    scanf("%d %d", &r.w, &r.h);
    printf("area %d\n", area(&r));
    printf("perimeter %d\n", perimeter(&r));
    printf("square %s\n", is_square(&r) ? "yes" : "no");
    return 0;
}
