def divmod_(a, b):
    return a // b, a % b


a, b = map(int, input().split())
q, r = divmod_(a, b)
print(q, r)
