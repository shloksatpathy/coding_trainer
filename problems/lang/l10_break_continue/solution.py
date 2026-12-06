import sys

kept = 0
total = 0
for word in sys.stdin.read().split():
    x = int(word)
    if x == 0 or x > 100:
        break
    if x < 0:
        continue
    kept += 1
    total += x
print("kept", kept, "sum", total)
