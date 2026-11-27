import pytest

from .heapsort import heapsort


@pytest.mark.parametrize("arr, expected", [
    ([], []),
    ([3], [3]),
    ([2, 1], [1, 2]),
    ([4, 1, 6, 2, 5, 3], [1, 2, 3, 4, 5, 6]),
    ([1, 2, 3, 4], [1, 2, 3, 4]),
    ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
    ([-2, 3, -2, 0, 3], [-2, -2, 0, 3, 3]),
    ([7, 7, 7], [7, 7, 7]),
])
def test_heapsort(arr, expected):
    assert heapsort(arr) is arr
    assert arr == expected
