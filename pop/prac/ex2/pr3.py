def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

# Ввод данных
arr = list(map(int, input("Массив: ").split()))
target = int(input("Искомое число: "))

# Выполнение поиска
index = binary_search(arr, target)

# Вывод результата
if index != -1:
    print(f"Элемент найден на позиции: {index}")
else:
    print("Элемент отсутствует в массиве")