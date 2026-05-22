def factorial(n):
    # Базовый случай: факториал 0 или 1 равен 1
    if n == 0 or n == 1:
        return 1
    # Рекурсивный случай: n! = n * (n-1)!
    return n * factorial(n - 1)

# Ввод данных
num = int(input("Число: "))

# Проверка на неотрицательность
if num < 0:
    print("Ошибка: факториал отрицательного числа не определён.")
else:
    result = factorial(num)
    print(f"Факториал: {result}")