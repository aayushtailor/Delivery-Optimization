import heapq


def dijkstra(graph, start, end):
    distances = {node: float("inf") for node in graph}
    previous = {}

    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (distance, neighbor)
                )

    if distances[end] == float("inf"):
        return [], float("inf")

    path = []
    current = end

    while current != start:
        path.insert(0, current)
        current = previous[current]

    path.insert(0, start)

    return path, distances[end]
