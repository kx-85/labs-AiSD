def dfs(u):
    vis[u] = 1
    for w in range(n):
        if a[u][w] == '1' and not vis[w]:
            dfs(w)

n, s = map(int, input().split())
a = []
for i in range(n):
    a.append(input().split())
vis = [0] * n

dfs(s - 1)
print(sum(vis))
