import random
import time

def selection_sort(arr):
    a = arr.copy()
    n = len(a)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
    return a

def insertion_sort(arr):
    a = arr.copy()
    n = len(a)
    for i in range(1, n):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def benchmark(arr_size, seed=None):
    if seed is not None:
        random.seed(seed)
    # Генерируем массив фиксированной случайности
    base = [random.randint(0, max(1, arr_size * 10)) for _ in range(arr_size)]
    print(f"Исходный массив ({arr_size} элементов):")
    print(base)
    
    # Сортировка выбором
    a_sel = base.copy()
    t0 = time.perf_counter()
    sorted_sel = selection_sort(a_sel)
    t1 = time.perf_counter()
    duration_sel = (t1 - t0) * 1000  # мс

    # Сортировка вставками
    a_ins = base.copy()
    t0 = time.perf_counter()
    sorted_ins = insertion_sort(a_ins)
    t1 = time.perf_counter()
    duration_ins = (t1 - t0) * 1000  # мс

    print("\nРезультаты сравнения:")
    print(f"Сортировка выбором: {' '.join(map(str, sorted_sel))} (время: {duration_sel:.3f} мс)")
    print(f"Сортировка вставками: {' '.join(map(str, sorted_ins))} (время: {duration_ins:.3f} мс)")

    return {
        "size": arr_size,
        "base": base,
        "sel": sorted_sel,
        "ins": sorted_ins,
        "time_sel_ms": duration_sel,
        "time_ins_ms": duration_ins
    }

if __name__ == "__main__":
    # Пример: размер массива 5, фиксированное зерно для воспроизводимости
    result = benchmark(arr_size=5, seed=42)