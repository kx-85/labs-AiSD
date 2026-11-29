n, m = map(int, input().split())
g = [set() for _ in range(n + 1)]
for i in range(m):
    a, b = map(int, input().split())
    if a != b:
        g[a].add(b)
        g[b].add(a)

for v in range(1, n + 1):
    if len(g[v]) != n - 1:
        print('NO')
        exit()

print('YES')
