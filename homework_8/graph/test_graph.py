import pytest

from .graph import connected_components


@pytest.mark.parametrize("graph, expected", [
    ({}, []),
    ({"A": []}, [["A"]]),
    ({0: [], 1: [], 2: []}, [[0], [1], [2]]),
    ({"A": ["B"], "B": ["A"]}, [["A", "B"]]),
    ({"A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B"],
      "D": ["E"], "E": ["D"], "F": []}, [["A", "B", "C"], ["D", "E"], ["F"]]),
    ({1: [], 2: [1, 1, 2], 3: [4], 5: [4]}, [[1, 2], [3, 4, 5]]),
    pytest.param(
        {"A": ["B"], "B": ["A"], "C": ["D", "B"], "D": ["C"]},
        [["A", "B", "C", "D"]], id="one_sided_bridge",
    ),
    ({1: [1, 1], 2: [2]}, [[1], [2]]),
])
def test_components(graph, expected):
    components = [sorted(group) for group in connected_components(graph)]
    assert sorted(components) == sorted(sorted(group) for group in expected)


def test_long_chain():
    graph = {i: [i + 1] for i in range(1500)}
    assert connected_components(graph) == [list(range(1501))]
