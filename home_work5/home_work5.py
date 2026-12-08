def dijkstra(graph, start):
    distances = {vertex: float("inf") for vertex in graph}
    distances[start] = 0
    unvisited = set(graph.keys())

    while unvisited:
        current = None
        min_distance = float("inf")
        for vertex in unvisited:
            if distances[vertex] < min_distance:
                min_distance = distances[vertex]
                current = vertex

        if current is None:
            break

        unvisited.remove(current)

        for neighbor, weight in graph[current].items():
            if neighbor in unvisited:
                new_distance = distances[current] + weight
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance

    return distances


graph_weighted = {
    'A': {'B': 3, 'C': 6, 'D': 1},
    'B': {'A': 3, 'E': 8},
    'C': {'A': 6, 'D': 4, 'E': 4},
    'D': {'A': 1, 'C': 4, 'E': 12},
    'E': {'B': 8, 'C': 4, 'D': 12}
}
start = 'A'

result = dijkstra(graph_weighted, start)
print(f"Найкоротші відстані: {result}")
