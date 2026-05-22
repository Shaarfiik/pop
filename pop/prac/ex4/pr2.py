# Ввод данных
capacity = int(input("Вместимость: "))

items = []
print("Предметы (слева вес, справа ценность):")
i = 1
while True:
    try:
        # Считываем строку, если она пустая (двойной Enter), прерываем ввод
        line = input()
        if not line:
            break
        weight, value = map(int, line.split())
        # Сохраняем индекс (для вывода), вес, ценность и рассчитываем выгоду
        items.append({
            'index': i,
            'weight': weight,
            'value': value,
            'ratio': value / weight
        })
        i += 1
    except EOFError:
        break

# Сортировка предметов по убыванию отношения ценности к весу
items_sorted = sorted(items, key=lambda x: x['ratio'], reverse=True)

# Жадный выбор предметов
remaining_capacity = capacity
total_value = 0
selected_items = []

for item in items_sorted:
    if item['weight'] <= remaining_capacity:
        # Если предмет помещается целиком, берем его
        selected_items.append(item['index'])
        total_value += item['value']
        remaining_capacity -= item['weight']

# Вывод результата
print("Выбраны предметы:", ", ".join(map(str, selected_items)))
print("Итоговая ценность:", total_value)