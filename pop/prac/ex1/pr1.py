def bubble_sort_with_counters(arr):
    n = len(arr)
    a = arr.copy()
    comparisons = 0
    swaps = 0

    # Выведем исходный массив
    print("Исходный массив:", " ".join(map(str, a)))

    # Флаг для раннего выхода из цикла (необязательно, но оптимизирует)
    for i in range(n):
        swapped = False
        # В каждом проходе последний i элементов уже на месте
        for j in range(0, n - i - 1):
            comparisons += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                swapped = True
        if not swapped:
            break

    print("Отсортированный массив:", " ".join(map(str, a)))
    print("Количество сравнений:", comparisons)
    print("Количество обменов:", swaps)
    return a, comparisons, swaps

# Пример использования
if __name__ == "__main__":
    arr = [5, 1, 4, 2, 8]
    bubble_sort_with_counters(arr)