n = int(input())
a = list(map(int, input().split()))
best = a.index(max(a))
print("max", a[best], "at", best)
total = 0
running = []
for x in a:
    total += x
    running.append(total)
print("running", *running)
print("above", sum(1 for x in a if x * n > total))
