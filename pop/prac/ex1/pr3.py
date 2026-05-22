def bubble_sort_optimized(arr):
    a = arr.copy()
    n = len(a)
    passes = 0
    swapped = True

    while swapped and passes < n - 1:
        swapped = False
        for i in range(n - passes - 1):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
        passes += 1

    return a, passes

# Пример использования
if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5]  # входной массив
    sorted_arr, passes = bubble_sort_optimized(arr)

    if passes == 1:
        print("Массив уже отсортирован.")
    else:
        print("Массив после сортировки:", " ".join(map(str, sorted_arr)))
    print("Количество проходов:", passes)