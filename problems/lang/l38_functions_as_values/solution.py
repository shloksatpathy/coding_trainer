name = input()
n = int(input())
a = list(map(int, input().split()))
ops = {"double": lambda x: 2 * x, "square": lambda x: x * x, "negate": lambda x: -x}
op = ops[name]
print(*[op(x) for x in a])
