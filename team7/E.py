def dijkstra(rejs, n, start, end):
    visit = [False] * n
    dist = [float('inf')] * n
    dist[start] = 0

    for _ in range(n):
        min_dist = float('inf')
        min_idx = -1
        for i in range(n):
            if not visit[i] and dist[i] < min_dist:
                min_dist = dist[i]
                min_idx = i
        if min_idx == -1:
            break
        visit[min_idx] = True
        for a, t1, b, t2 in rejs:
            if a == min_idx and dist[min_idx] <= t1:
                if t2 < dist[b]:
                    dist[b] = t2

    return dist[end] if dist[end] != float('inf') else -1


N = int(input())
d, v = map(int, input().split())
R = int(input())

rejs = []
for _ in range(R):
    a, t1, b, t2 = map(int, input().split())
    rejs.append((a - 1, t1, b - 1, t2))

print(dijkstra(rejs, N, d - 1, v - 1))
