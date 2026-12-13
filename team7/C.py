def dijkstra(graph, start, end):
    n = len(graph)
    visit = [False] * n
    dist = [float('inf')] * n
    prev = [-1] * n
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
                    prev[i] = min_idx

    if dist[end] == float('inf'):
        return [-1]

    path = []
    v = end
    while v != -1:
        path.append(v + 1)
        v = prev[v]
    path.reverse()
    return path


N, S, F = map(int, input().split())
S -= 1
F -= 1

graph = []
for _ in range(N):
    graph.append(list(map(int, input().split())))

print(*dijkstra(graph, S, F))
