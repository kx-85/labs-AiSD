n, m = map(int, input().split())
e = []
for i in range(m):
    u, v = map(int, input().split())
    e.append((u, v))
perm = list(map(int, input().split()))
pos = [0] * (n + 1)
for i in range(n):
    pos[perm[i]] = i
for u, v in e:
    if pos[u] > pos[v]:
        print('NO')
        exit()
print('YES')
