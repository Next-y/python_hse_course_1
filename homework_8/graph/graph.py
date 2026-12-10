from collections import deque


def connected_components(graph):
    neighbors = {vertex: [] for vertex in graph}
    for vertex, adjacent in graph.items():
        for other in adjacent:
            neighbors[vertex].append(other)
            neighbors.setdefault(other, []).append(vertex)

    components = []
    visited = set()
    for start in neighbors:
        if start in visited:
            continue
        visited.add(start)
        queue = deque([start])
        component = []
        while queue:
            vertex = queue.popleft()
            component.append(vertex)
            for other in neighbors[vertex]:
                if other not in visited:
                    visited.add(other)
                    queue.append(other)
        components.append(component)
    return components


if __name__ == "__main__":
    graph = {"A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B"],
             "D": ["E"], "E": ["D"], "F": []}
    for component in connected_components(graph):
        print(*component)
