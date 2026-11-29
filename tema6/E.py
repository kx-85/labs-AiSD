n, m = map(int, input().split())
g = [[] for _ in range(n + 1)]
for i in range(m):
    a, b = map(int, input().split())
    g[a].append(b)
    g[b].append(a)

vis = [0] * (n + 1)
res = []
for s in range(1, n + 1):
    if not vis[s]:
        vis[s] = True
        comp = [s]
        i = 0
        while i < len(comp):
            v = comp[i]
            i += 1
            for w in g[v]:
                if not vis[w]:
                    vis[w] = True
                    comp.append(w)
        res.append(comp)
print(len(res))
for comp in res:
    print(len(comp))
    print(*comp)
