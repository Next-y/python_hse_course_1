from makeheap.makeheap import makeheap, sift_down


def first_k(nums, k):
    if not isinstance(k, int):
        raise TypeError("k должно быть целым числом")
    if not 1 <= k <= len(nums):
        raise ValueError("k должно быть от 1 до длины списка")
    return nums[:k]


def find_kth_largest(nums, k):
    heap = first_k(nums, k)
    makeheap(heap)
    for i in range(k, len(nums)):
        if nums[i] > heap[0]:
            heap[0] = nums[i]
            sift_down(heap, 0)
    return heap[0]


def find_kth_largest_heapq(nums, k):
    import heapq

    heap = first_k(nums, k)
    heapq.heapify(heap)
    for i in range(k, len(nums)):
        if nums[i] > heap[0]:
            heapq.heapreplace(heap, nums[i])
    return heap[0]
