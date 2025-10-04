import random
import time
import matplotlib.pyplot as plt

from LabAlgoritmi.ES_1.pQueue_heap import MinHeap
from LabAlgoritmi.ES_1.pQueue_ListaConcatenata import UnsortedLinkedListPQ
from LabAlgoritmi.ES_1.pQueue_ListaConcatenataOrd import SortedLinkedListPQ

def benchmark_insert(pq_class, data):
    pq = pq_class()
    start = time.perf_counter()
    for x in data:
        pq.insert(x)
    end = time.perf_counter()
    return end - start


def benchmark_extract(pq_class, data):
    pq = pq_class()
    for x in data:  #inseriamo tot elementi per riempire la coda
        pq.insert(x)
    start = time.perf_counter()
    while not pq.is_empty():
        pq.extract_min()
    end = time.perf_counter()
    return end - start


def run_experiments(sizes, repetitions=3):
    results = {
        "Heap_insert": [],
        "Heap_extract": [],
        "Unsorted_insert": [],
        "Unsorted_extract": [],
        "Sorted_insert": [],
        "Sorted_extract": [],
    }

    for n in sizes:
        print(f"Testing N={n}")
        data = [random.randint(0, 10**6) for _ in range(n)]

        heap_ins = heap_ext = uns_ins = uns_ext = sort_ins = sort_ext = 0
        for _ in range(repetitions):
            heap_ins += benchmark_insert(MinHeap, data)
            heap_ext += benchmark_extract(MinHeap, data)
            uns_ins += benchmark_insert(UnsortedLinkedListPQ, data)
            uns_ext += benchmark_extract(UnsortedLinkedListPQ, data)
            sort_ins += benchmark_insert(SortedLinkedListPQ, data)
            sort_ext += benchmark_extract(SortedLinkedListPQ, data)

        results["Heap_insert"].append(heap_ins / repetitions)
        results["Heap_extract"].append(heap_ext / repetitions)
        results["Unsorted_insert"].append(uns_ins / repetitions)
        results["Unsorted_extract"].append(uns_ext / repetitions)
        results["Sorted_insert"].append(sort_ins / repetitions)
        results["Sorted_extract"].append(sort_ext / repetitions)

    return results


def plot_results(sizes, results):
    plt.figure(figsize=(12, 6))

    #tempi di inserimento degli elementi
    plt.subplot(1, 2, 1)
    plt.plot(sizes, results["Heap_insert"], label="Heap")
    plt.plot(sizes, results["Unsorted_insert"], label="Lista non ordinata")
    plt.plot(sizes, results["Sorted_insert"], label="Lista ordinata")
    plt.xlabel("Dimensione input")
    plt.ylabel("Tempo (s)")
    plt.title("Tempi di inserimento")
    plt.legend()

    #tempi di estrazione minimo
    plt.subplot(1, 2, 2)
    plt.plot(sizes, results["Heap_extract"], label="Heap")
    plt.plot(sizes, results["Unsorted_extract"], label="Lista non ordinata")
    plt.plot(sizes, results["Sorted_extract"], label="Lista ordinata")
    plt.xlabel("Dimensione input")
    plt.ylabel("Tempo (s)")
    plt.title("Tempi di estrazione (extract_min)")
    plt.legend()

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    sizes = [1000, 5000, 10000, 20000]
    results = run_experiments(sizes, repetitions=3)
    plot_results(sizes, results)