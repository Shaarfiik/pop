def count_paths(start, end, graph, memo):
    # Используем кортеж (start, end) как ключ для кэша
    key = (start, end)
    
    # Если результат уже вычислен, возвращаем его
    if key in memo:
        return memo[key]

    # Базовый случай: если мы уже в целевой вершине, это 1 путь
    if start == end:
        return 1

    total = 0
    # Если из текущей вершины есть исходящие пути
    if start in graph:
        # Перебираем все соседние вершины, в которые можно попасть
        for next_city in graph[start]:
            total += count_paths(next_city, end, graph, memo)

    # Сохраняем результат в кэш, чтобы не пересчитывать заново
    memo[key] = total
    return total

# --- Основная часть программы ---

# Ввод данных
cities = input("Введите города: ").split()

# Инициализация структур данных
graph = {}
memo = {}

print("Введите возможные пути в город:")
for _ in range(len(cities)):
    line = input()
    if not line:
        continue
    
    # Разделяем левую и правую часть (например, "Б = А Е")
    left, right = line.split('=')
    city_from = left.strip()
    
    # Правая часть содержит список городов, куда можно попасть
    cities_to = [c.strip() for c in right.split()]
    graph[city_from] = cities_to

# Вычисляем количество путей для двух сегментов: А -> В и В -> И
paths_A_to_B = count_paths('А', 'В', graph, memo)
paths_B_to_I = count_paths('В', 'И', graph, memo)

# Общее количество путей, проходящих через В
total_paths = paths_A_to_B * paths_B_to_I

print(f"Всего путей: {total_paths}")