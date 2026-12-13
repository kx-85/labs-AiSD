def floyd_warshall(graph, N):
    dostig = [[graph[i][j] for j in range(N)] for i in range(N)]

    for k in range(N):
        for i in range(N):
            for j in range(N):
                if dostig[i][k] == 1 and dostig[k][j] == 1:
                    dostig[i][j] = 1
    return dostig


N = int(input())
graph = []
for _ in range(N):
    graph.append(list(map(int, input().split())))
dostig = floyd_warshall(graph, N)
for i in range(N):
    print(*dostig[i])
