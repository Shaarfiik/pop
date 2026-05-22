def binary_search_with_steps(arr, target):
    left = 0
    right = len(arr) - 1
    steps = 0

    while left <= right:
        steps += 1
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid, steps
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1, steps

# Ввод данных
arr = list(map(int, input("Массив: ").split()))
target = int(input("Искомое число: "))

# Выполнение поиска
index, steps = binary_search_with_steps(arr, target)

# Вывод результата
if index != -1:
    print("Элемент найден.")
else:
    print("Элемент отсутствует в массиве.")
print(f"Количество шагов: {steps}")