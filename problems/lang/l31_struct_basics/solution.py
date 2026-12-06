from dataclasses import dataclass


@dataclass
class Point:
    x: int
    y: int


x1, y1, x2, y2 = map(int, input().split())
a, b = Point(x1, y1), Point(x2, y2)
dx, dy = a.x - b.x, a.y - b.y
print("dist2", dx * dx + dy * dy)
print(f"mid {(a.x + b.x) / 2:.1f} {(a.y + b.y) / 2:.1f}")
