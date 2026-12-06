n, x, y = map(int, input().split())
a, b = 0, 1
for _ in range(n):
    a, b = b, a + b
print("fib", a)
x, y = y, x
print("swapped", x, y)
