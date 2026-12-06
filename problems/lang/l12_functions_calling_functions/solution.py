def is_prime(k):
    if k < 2:
        return False
    d = 2
    while d * d <= k:
        if k % d == 0:
            return False
        d += 1
    return True


def next_prime(n):
    k = n + 1
    while not is_prime(k):
        k += 1
    return k


print(next_prime(int(input())))
