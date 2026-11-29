def dfs(v):
    vis[v] = 1
    for w in range(n):
        if a[v][w] == '1':
            if vis[w] == 0:
                dfs(w)
            elif vis[w] == 1:
                print(1)
                exit()
    vis[v] = 2


n = int(input())
a = []
for i in range(n):
    a.append(input().split())
vis = [0] * n
c = False
for v in range(n):
    if vis[v] == 0:
        dfs(v)
print(0)
