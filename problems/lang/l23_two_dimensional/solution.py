r, c = map(int, input().split())
g = [list(map(int, input().split())) for _ in range(r)]
for j in range(c):
    print(*[g[i][j] for i in range(r)])
