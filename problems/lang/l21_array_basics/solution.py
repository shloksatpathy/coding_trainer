n = int(input())
a = []
while len(a) < n:
    a += map(int, input().split())
print(*a[::-1])
print("sum", sum(a))
print("max", max(a))
