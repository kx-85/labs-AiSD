n = int(input())
a = []
for i in range(n):
    a.append(input().split())
s, t = map(int, input().split())
s -= 1
t -= 1
d = [-1] * n
pr = [-1] * n
d[s] = 0
q = [s]
i = 0
while i < len(q):
    v = q[i]
    i += 1
    for w in range(n):
        if a[v][w] == '1' and d[w] == -1:
            d[w] = d[v] + 1
            pr[w] = v
            q.append(w)
if d[t] == -1:
    print(-1)
else:
    print(d[t])
    if d[t] > 0:
        pa = [t]
        while pr[pa[-1]] != -1:
            pa.append(pr[pa[-1]])
        pa.reverse()
        print(*[v + 1 for v in pa])
