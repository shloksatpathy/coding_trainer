a, b, s = map(int, input().split())
print(*range(a, b + 1, s))
print(*range(b, a - 1, -s))
