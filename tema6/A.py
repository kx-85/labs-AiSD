n = int(input())
a = []
for _ in range(n):
    row = list(map(int, input().split()))
    a.append(row)
for i in range(n):
    for j in range(n):
        if a[i][i]!=0 or a[i][j] != a[j][i]:
            print("NO")
            exit()
print("YES")
