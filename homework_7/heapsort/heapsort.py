def sift_down(arr, i, size):
    while 2 * i + 1 < size:
        child = 2 * i + 1
        if child + 1 < size and arr[child + 1] > arr[child]:
            child += 1
        if arr[i] >= arr[child]:
            break
        arr[i], arr[child] = arr[child], arr[i]
        i = child


def heapsort(arr):
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        sift_down(arr, i, n)

    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        sift_down(arr, 0, end)
    return arr
