def quick_sort(arr):
    # Базовый случай: массив из 0 или 1 элемента уже отсортирован
    if len(arr) <= 1:
        return arr

    # Выбираем опорный элемент (в данном случае — последний)
    pivot = arr[-1]

    # Разделяем массив на три части:
    left = [x for x in arr[:-1] if x <= pivot]  # элементы меньше или равные опорному
    right = [x for x in arr[:-1] if x > pivot]  # элементы больше опорного

    # Рекурсивно сортируем левую и правую части и объединяем результат
    return quick_sort(left) + [pivot] + quick_sort(right)

# Пример использования
arr = [10, 7, 8, 9, 1, 5]
sorted_arr = quick_sort(arr)
print("Отсортированный массив:", ' '.join(map(str, sorted_arr)))