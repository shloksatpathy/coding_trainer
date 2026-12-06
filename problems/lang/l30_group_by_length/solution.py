n = int(input())
words = input().split()
g = {}
for w in words:
    g.setdefault(len(w), []).append(w)
for length in sorted(g):
    print(f"{length}:", *g[length])
