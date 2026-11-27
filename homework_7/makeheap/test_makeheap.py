import pytest

from .makeheap import makeheap, makeheap_n_log_n


@pytest.mark.parametrize("nums", [
    [],
    [8],
    [2, 1],
    [7, 3, 5, 1, 6, 2],
    [-3, -1, 0, 2, 4],
    [6, 5, 4, 3, 2, 1, 0],
    [2, -1, 2, -1, 0],
    [4, 4, 4, 4],
])
def test_makeheap(nums):
    for build in (makeheap_n_log_n, makeheap):
        arr = nums.copy()
        assert build(arr) is arr
        assert sorted(arr) == sorted(nums)
        assert all(arr[(i - 1) // 2] <= arr[i] for i in range(1, len(arr)))
