def find_index(a, target):
    for i, x in enumerate(a):
        if x == target:
            return i
    return None


n = int(input())
a = list(map(int, input().split()))
target = int(input())
r = find_index(a, target)
print("not found" if r is None else f"found at {r}")
