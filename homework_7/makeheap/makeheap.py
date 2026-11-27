def makeheap_n_log_n(arr):
    for i in range(1, len(arr)):
        while i > 0:
            parent = (i - 1) // 2
            if arr[parent] <= arr[i]:
                break
            arr[parent], arr[i] = arr[i], arr[parent]
            i = parent
    return arr


def sift_down(arr, i):
    n = len(arr)
    while 2 * i + 1 < n:
        child = 2 * i + 1
        if child + 1 < n and arr[child + 1] < arr[child]:
            child += 1
        if arr[i] <= arr[child]:
            break
        arr[i], arr[child] = arr[child], arr[i]
        i = child


def makeheap(arr):
    for i in range(len(arr) // 2 - 1, -1, -1):
        sift_down(arr, i)
    return arr
