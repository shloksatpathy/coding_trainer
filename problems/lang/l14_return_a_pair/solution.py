def min_max(a, b, c):
    return min(a, b, c), max(a, b, c)


a, b, c = map(int, input().split())
lo, hi = min_max(a, b, c)
print("min", lo, "max", hi)
