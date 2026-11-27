from random import Random
from statistics import median
from time import perf_counter_ns

from heapsort.heapsort import heapsort
from heapsort.mergesort import mergesort
from makeheap.makeheap import makeheap, makeheap_n_log_n


def time_ms(func, nums):
    arr = nums.copy()
    start = perf_counter_ns()
    _ = func(arr)
    return (perf_counter_ns() - start) / 1_000_000


def benchmark():
    print("Время в мс, медиана пяти запусков")
    print("n | порядок | makeheap_n_log_n | makeheap | heapsort | sorted | mergesort")
    methods = (makeheap_n_log_n, makeheap, heapsort, sorted, mergesort)
    for n in (4000, 40000):
        ascending = list(range(n))
        shuffled = ascending.copy()
        Random(42).shuffle(shuffled)
        cases = [("прямой", ascending), ("обратный", ascending[::-1]), ("случайный", shuffled)]
        for order, nums in cases:
            times = []
            for method in methods:
                samples = [time_ms(method, nums) for _ in range(5)]
                times.append(f"{median(samples):.3f}")
            print(n, order, *times, sep=" | ")


if __name__ == "__main__":
    benchmark()
