from enum import Enum


class Dir(Enum):
    N = 0
    E = 1
    S = 2
    W = 3


n = int(input())
x = y = 0
d = Dir.N
for _ in range(n):
    parts = input().split()
    if parts[0] == "L":
        d = Dir((d.value + 3) % 4)
    elif parts[0] == "R":
        d = Dir((d.value + 1) % 4)
    else:
        k = int(parts[1])
        match d:
            case Dir.N:
                y += k
            case Dir.E:
                x += k
            case Dir.S:
                y -= k
            case Dir.W:
                x -= k
print(x, y, d.name)
