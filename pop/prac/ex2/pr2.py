# Ввод массива и искомого числа
arr = list(map(int, input("Массив: ").split()))
target = int(input("Искомое число: "))

# Поиск всех вхождений
positions = []
for i in range(len(arr)):
    if arr[i] == target:
        positions.append(i)

# Вывод результата
if positions:
    print("Элемент найден на позициях:", " ".join(map(str, positions)))
else:
    print("Элемент отсутствует в массиве")