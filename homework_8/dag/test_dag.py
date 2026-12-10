import pytest

from .dag import analyze_dag


@pytest.mark.parametrize("graph", [
    {},
    {"A": []},
    {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []},
    {1: [2, 2], 3: [4], 5: []},
    pytest.param({"B": ["C"], "C": [], "A": ["B"]}, id="edge_to_finished_tree"),
])
def test_topological_order(graph):
    kind, order = analyze_dag(graph)
    vertices = set(graph)
    for neighbors in graph.values():
        vertices.update(neighbors)
    assert kind == "order"
    assert len(order) == len(vertices) and set(order) == vertices
    position = {vertex: i for i, vertex in enumerate(order)}
    for vertex, neighbors in graph.items():
        assert all(position[vertex] < position[other] for other in neighbors)


@pytest.mark.parametrize("graph", [
    {"A": ["A"]},
    {1: [2], 2: [1]},
    {"A": ["B"], "B": ["C"], "C": ["D"], "D": ["B"]},
    {"S": ["T"], "T": [], "A": ["B"], "B": ["C"], "C": ["D", "B"], "D": []},
    {0: [1, 2], 1: [0], 2: [0]},
])
def test_cycle(graph):
    kind, cycle = analyze_dag(graph)
    assert kind == "cycle"
    assert len(cycle) >= 2 and cycle[0] == cycle[-1]
    assert len(set(cycle[:-1])) == len(cycle) - 1
    for vertex, other in zip(cycle, cycle[1:]):
        assert other in graph[vertex]


def test_long_chain():
    graph = {i: [i + 1] for i in range(1500)}
    assert analyze_dag(graph) == ("order", list(range(1501)))
