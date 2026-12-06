n = int(input())
d = {}
for _ in range(n):
    k, v = input().split()
    d[k] = int(v)
q = int(input())
for _ in range(q):
    k = input()
    print(d[k] if k in d else "none")
