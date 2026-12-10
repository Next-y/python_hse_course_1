def analyze_dag(graph):
    finished = set()
    order = []
    for start in graph:
        if start in finished:
            continue
        stack = [(start, iter(graph[start]))]
        active = {start: 0}
        while stack:
            vertex, neighbors = stack[-1]
            for neighbor in neighbors:
                if neighbor in active:
                    cycle = [v for v, _ in stack[active[neighbor]:]]
                    cycle.append(neighbor)
                    return "cycle", cycle
                if neighbor not in finished:
                    active[neighbor] = len(stack)
                    stack.append((neighbor, iter(graph.get(neighbor, ()))))
                    break
            else:
                stack.pop()
                del active[vertex]
                finished.add(vertex)
                order.append(vertex)

    order.reverse()
    return "order", order


if __name__ == "__main__":
    for graph in ({"A": ["B", "C"], "B": ["D"], "C": ["D"]},
                  {"A": ["B"], "B": ["C"], "C": ["B"]}):
        kind, vertices = analyze_dag(graph)
        print("Цикл" if kind == "cycle" else "Топологический порядок", *vertices)
