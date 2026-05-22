# Ввод данных
n = int(input())
students = []

for _ in range(n):
    # Считываем строку и разделяем на части
    last_name, first_name, group = input().split()
    students.append((last_name, first_name, group))

# Фамилия для поиска
search_last_name = input()

# Поиск студентов по фамилии
found_students = [s for s in students if s[0] == search_last_name]

# Вывод результата
if found_students:
    print("Найден студент:")
    for student in found_students:
        print(f"{student[0]} {student[1]} {student[2]}")
else:
    print("Запись отсутствует.")