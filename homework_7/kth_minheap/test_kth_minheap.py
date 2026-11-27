import pytest

from .kth_minheap import find_kth_largest, find_kth_largest_heapq


@pytest.mark.parametrize("nums, k, expected", [
    ([3, 2, 1, 5, 6, 4], 2, 5),
    ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4),
    ([8], 1, 8),
    ([-6, -2, -4], 1, -2),
    ([4, -3, 1, 4], 4, -3),
    ([9, 7, 2, 7, 7], 3, 7),
    ([5, 5, 5, 5], 2, 5),
])
def test_kth(nums, k, expected):
    before = nums.copy()
    for find in (find_kth_largest, find_kth_largest_heapq):
        assert find(nums, k) == expected
        assert nums == before


@pytest.mark.parametrize("nums, k, error", [
    ([], 1, ValueError),
    ([3, 2], 0, ValueError),
    ([3, 2], 3, ValueError),
    ([3, 2], 1.5, TypeError),
])
def test_invalid_k(nums, k, error):
    for find in (find_kth_largest, find_kth_largest_heapq):
        with pytest.raises(error):
            find(nums, k)
