# Входные данные
n = int(input())
students = []

for _ in range(n):
    # Считываем строку, разделяем на части
    last_name, first_name, score = input().split()
    students.append((last_name, first_name, float(score)))

# Сортировка: сначала по баллу (по убыванию), затем по фамилии (по возрастанию)
students_sorted = sorted(students, key=lambda x: (-x[2], x[0]))

# Выводим топ-5 (или меньше, если студентов меньше 5)
print(n)
for student in students_sorted[:5]:
    print(f"{student[0]} {student[1]} {student[2]}")