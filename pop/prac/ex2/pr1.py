# Ввод массива и искомого числа
arr = list(map(int, input("Массив: ").split()))
target = int(input("Искомое число: "))

# Линейный поиск
found_index = -1
for i in range(len(arr)):
    if arr[i] == target:
        found_index = i
        break

# Вывод результата
if found_index != -1:
    print(f"Элемент найден на позиции: {found_index}")
else:
    print("Элемент отсутствует в массиве")