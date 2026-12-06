#include <stdio.h>
#include <string.h>

enum Dir { NORTH, EAST, SOUTH, WEST };

int main(void) {
    int n, x = 0, y = 0;
    enum Dir d = NORTH;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        char cmd[4];
        scanf("%3s", cmd);
        if (strcmp(cmd, "L") == 0) {
            d = (d + 3) % 4;
        } else if (strcmp(cmd, "R") == 0) {
            d = (d + 1) % 4;
        } else {
            int k;
            scanf("%d", &k);
            switch (d) {
                case NORTH: y += k; break;
                case EAST: x += k; break;
                case SOUTH: y -= k; break;
                case WEST: x -= k; break;
            }
        }
    }
    printf("%d %d %c\n", x, y, "NESW"[d]);
    return 0;
}
