class Rect:
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h

    def perimeter(self):
        return 2 * (self.w + self.h)

    def is_square(self):
        return self.w == self.h


w, h = map(int, input().split())
r = Rect(w, h)
print("area", r.area())
print("perimeter", r.perimeter())
print("square", "yes" if r.is_square() else "no")
