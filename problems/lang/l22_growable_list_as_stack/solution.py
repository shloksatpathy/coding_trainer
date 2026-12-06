q = int(input())
a = []
for _ in range(q):
    parts = input().split()
    if parts[0] == "push":
        a.append(int(parts[1]))
    elif not a:
        print("empty")
    elif parts[0] == "pop":
        print(a.pop())
    else:
        print(a[-1])
