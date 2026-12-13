import heapq


def dijkstra(graph, start):
    n = len(graph)
    dist = [2009000999] * n
    dist[start] = 0
    heap = [start]

    while heap:
        cur_dist, v = divmod(heapq.heappop(heap), n)
        if cur_dist > dist[v]:
            continue
        for rebro in graph[v]:
            w, u = divmod(rebro, n)
            new_dist = cur_dist + w
            if new_dist < dist[u]:
                dist[u] = new_dist
                heapq.heappush(heap, new_dist * n + u)
    return dist


NUM = int(input())
for _ in range(NUM):
    N, M = map(int, input().split())

    graph = [[] for _ in range(N)]
    for _ in range(M):
        a, b, w = map(int, input().split())
        graph[a].append(w * N + b)
        graph[b].append(w * N + a)

    S = int(input())

    print(*dijkstra(graph, S))
