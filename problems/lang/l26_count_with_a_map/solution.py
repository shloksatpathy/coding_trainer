import sys

words = sys.stdin.read().split()[1:]
d = {}
for w in words:
    d[w] = d.get(w, 0) + 1
for w in sorted(d):
    print(w, d[w])
