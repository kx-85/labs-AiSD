n = int(input())
a = []
for i in range(n):
    a.append(input().split())
so = []
si = []
for v in range(n):
    h_i = False
    h_o = False
    for u in range(n):
        if a[u][v] == '1':
            h_i = True
        if a[v][u] == '1':
            h_o = True

    if not h_i:
        so.append(v + 1)
    if not h_o:
        si.append(v + 1)

print(len(so))
for v in so:
    print(v)
print(len(si))
for v in si:
    print(v)
  
