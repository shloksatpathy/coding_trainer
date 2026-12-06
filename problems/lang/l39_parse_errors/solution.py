n = int(input())
words = input().split()
total = 0
invalid = 0
for w in words:
    try:
        total += int(w)
    except ValueError:
        invalid += 1
print("sum", total, "invalid", invalid)
