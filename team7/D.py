def dijkstra(graph, start, end):
    n = len(graph)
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
        for i in range(n):
            if graph[min_idx][i] >= 0:
                new_dist = dist[min_idx] + graph[min_idx][i]
                if new_dist < dist[i]:
                    dist[i] = new_dist

    return dist[end] if dist[end] != float('inf') else -1


N = int(input())
cost = list(map(int, input().split()))
M = int(input())

graph = [[-1] * N for _ in range(N)]
for _ in range(M):
    a, b = map(int, input().split())
    a -= 1
    b -= 1
    graph[a][b] = cost[a]
    graph[b][a] = cost[b]   

print(dijkstra(graph, 0, N - 1))
