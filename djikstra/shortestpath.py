n = int(input("Enter number of vertices: "))

graph = []

for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)

start = int(input("Enter starting vertex: "))

dist = [9999] * n
visited = [False] * n

dist[start] = 0

for i in range(n):
    min_dist = 9999
    u = -1

    for j in range(n):
        if not visited[j] and dist[j] < min_dist:
            min_dist = dist[j]
            u = j

    if u == -1:
        break

    visited[u] = True

    for v in range(n):
        if graph[u][v] != 0 and not visited[v]:
            if dist[u] + graph[u][v] < dist[v]:
                dist[v] = dist[u] + graph[u][v]

print("Shortest distances:")

for i in range(n):
    print(start, "->", i, "=", dist[i])