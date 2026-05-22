def find_greedy_path(graph, start_index):
    n = len(graph)
    visited = [False] * n
    path = []
    total_distance = 0

    current_city = start_index
    visited[current_city] = True
    path.append(current_city)

    # Пока не посетили все города
    for _ in range(n - 1):
        min_distance = float('inf')
        next_city = -1

        # Ищем ближайший непосещённый город
        for i in range(n):
            if not visited[i] and graph[current_city][i] > 0 and graph[current_city][i] < min_distance:
                min_distance = graph[current_city][i]
                next_city = i

        if next_city == -1:
            break # Если все остальные города недостижимы

        # Обновляем данные
        total_distance += min_distance
        current_city = next_city
        visited[current_city] = True
        path.append(current_city)

    return path, total_distance

# --- Основная часть программы ---

# Ввод данных
n = int(input("Введите количество городов: "))
print("Введите матрицу смежности (расстояния):")

graph = []
for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)

start_name = input("Введите название начального города (A, B, C, ...): ")
city_names = [chr(ord('A') + i) for i in range(n)]

# Поиск индекса начального города
start_index = city_names.index(start_name.upper())

# Выполнение алгоритма
path_indices, total_distance = find_greedy_path(graph, start_index)

# Формирование читаемого маршрута
path_names = " → ".join([city_names[i] for i in path_indices])

# Вывод результата
print(f"Кратчайший путь чтобы посетить все точки:")
print(path_names)
print(f"Займёт этот путь: {total_distance}")