def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


def digit_sum(m):
    if m == 0:
        return 0
    return m % 10 + digit_sum(m // 10)


n, m = map(int, input().split())
print("fib", fib(n))
print("digits", digit_sum(m))
