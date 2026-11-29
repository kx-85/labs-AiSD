def dfs(v):
    vis[v] = True
    for w in g[v]:
        if not vis[w]:
            dfs(w)

n, m = map(int, input().split())
g = [[] for _ in range(n + 1)]
for i in range(m):
    a, b = map(int, input().split())
    g[a].append(b)
    g[b].append(a)

vis = [False] * (n + 1)

dfs(1)
if m == n - 1 and sum(vis) == n:
    print('YES')
else:
    print('NO')
  
