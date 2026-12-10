from math import inf

import pytest

from .dijkstra import dijkstra


@pytest.mark.parametrize("graph, start, expected", [
    ({"A": []}, "A", {"A": 0}),
    ({"A": [("B", 8), ("C", 2)], "C": [("B", 1), ("D", 7)],
      "B": [("D", 2)], "D": []}, "A", {"A": 0, "B": 3, "C": 2, "D": 5}),
    ({"S": [("A", 0), ("B", 4)], "A": [("S", 0), ("B", 2)],
      "B": [], "X": [("B", 1)]}, "S", {"S": 0, "A": 0, "B": 2, "X": inf}),
    ({"A": [("A", 0), ("B", 3), ("B", 0.5)]}, "A", {"A": 0, "B": 0.5}),
    ({"A": [("B", 2)]}, "B", {"A": inf, "B": 0}),
    ({"S": [(1, 1), ("A", 1)]}, "S", {"S": 0, 1: 1, "A": 1}),
    pytest.param(
        {"S": [("A", 2), ("B", 2)], "A": [("X", 3)], "B": [("Y", 1)]},
        "S", {"S": 0, "A": 2, "B": 2, "X": 5, "Y": 3},
        id="equal_distances_with_two_branches",
    ),
])
def test_distances(graph, start, expected):
    assert dijkstra(graph, start) == expected


@pytest.mark.parametrize("graph, start", [
    ({}, "S"),
    ({"A": []}, "S"),
    ({"A": [], "B": [("C", -1)]}, "A"),
    ({"A": [("B", inf)]}, "A"),
    ({"A": [("B", float("nan"))]}, "A"),
])
def test_invalid_input(graph, start):
    with pytest.raises(ValueError):
        dijkstra(graph, start)
