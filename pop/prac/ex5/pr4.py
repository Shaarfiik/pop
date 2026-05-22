import tkinter as tk

# Создаём окно
root = tk.Tk()
root.title("Движение объекта")

# Создаём холст
canvas_width, canvas_height = 600, 200
canvas = tk.Canvas(root, width=canvas_width, height=canvas_height, bg='white')
canvas.pack()

# Создаём квадрат (объект)
square_size = 40
x = 0  # начальная координата по x
y = canvas_height // 2 - square_size // 2  # центрируем по вертикали
square = canvas.create_rectangle(x, y, x + square_size, y + square_size, fill='red')

# Скорость движения (пикселей за шаг)
dx = 5

# Функция для движения квадрата
def move_square():
    global x
    # Получаем текущие координаты квадрата
    x1, y1, x2, y2 = canvas.coords(square)
    # Если квадрат не достиг правого края, двигаем его
    if x2 < canvas_width:
        canvas.move(square, dx, 0)
        # Запрашиваем повторный вызов через 30 мс (анимация)
        root.after(30, move_square)

# Запускаем анимацию
move_square()

# Запускаем окно
root.mainloop()