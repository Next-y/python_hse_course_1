from heapq import heappop, heappush
from itertools import count
from math import inf


def dijkstra(graph, start):
    distances = dict.fromkeys(graph, inf)
    for edges in graph.values():
        for neighbor, weight in edges:
            if not 0 <= weight < inf:
                raise ValueError("Вес ребра должен быть конечным и неотрицательным")
            distances.setdefault(neighbor, inf)
    if start not in distances:
        raise ValueError("Стартовой вершины нет в графе")

    distances[start] = 0
    counter = count()
    heap = [(0, next(counter), start)]
    while heap:
        distance, _, vertex = heappop(heap)
        if distance != distances[vertex]:
            continue
        for neighbor, weight in graph.get(vertex, ()):
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heappush(heap, (candidate, next(counter), neighbor))
    return distances


if __name__ == "__main__":
    graph = {"A": [("B", 8), ("C", 2)], "C": [("B", 1), ("D", 7)],
             "B": [("D", 2)], "D": []}
    print(dijkstra(graph, "A"))
