#include <stdio.h>

typedef struct {
    int x;
    int y;
} Point;

int main(void) {
    Point a, b;
    scanf("%d %d %d %d", &a.x, &a.y, &b.x, &b.y);
    int dx = a.x - b.x, dy = a.y - b.y;
    printf("dist2 %d\n", dx * dx + dy * dy);
    printf("mid %.1f %.1f\n", (a.x + b.x) / 2.0, (a.y + b.y) / 2.0);
    return 0;
}
