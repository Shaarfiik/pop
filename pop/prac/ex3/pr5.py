def power(base, exponent):
    # База рекурсии: любое число в степени 0 равно 1
    if exponent == 0:
        return 1
    # Рекурсивный случай: умножаем основание на результат для (n-1) степени
    return base * power(base, exponent - 1)

# Ввод данных от пользователя
base = int(input("Число: "))
exponent = int(input("Степень: "))

# Проверка на неотрицательную степень (для данной реализации)
if exponent < 0:
    print("Ошибка: степень должна быть неотрицательным целым числом.")
else:
    result = power(base, exponent)
    print(f"Результат: {result}")