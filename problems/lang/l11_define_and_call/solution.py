def clamp(x, lo, hi):
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x


def show(label, value):
    print(f"{label}: {value}")


x, lo, hi = map(int, input().split())
show("input", x)
show("clamped", clamp(x, lo, hi))
