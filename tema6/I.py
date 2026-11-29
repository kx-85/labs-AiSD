data = []
while len(data) < 5:
    data += input().split()
n, x1, y1, x2, y2 = map(int, data)
p = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]
d = [[-1] * (n + 1) for _ in range(n + 1)]
pr = [[None] * (n + 1) for _ in range(n + 1)]
d[x1][y1] = 0
q = [(x1, y1)]
i = 0
while i < len(q):
    x, y = q[i]
    i += 1
    for dx, dy in p:
        a = x + dx
        b = y + dy
        if 1 <= a <= n and 1 <= b <= n and d[a][b] == -1:
            d[a][b] = d[x][y] + 1
            pr[a][b] = (x, y)
            q.append((a, b))
pa = []
cur = (x2, y2)
while cur is not None:
    pa.append(cur)
    cur = pr[cur[0]][cur[1]]
pa.reverse()
print(len(pa) - 1)
for p in pa:
    print(p[0], p[1])
