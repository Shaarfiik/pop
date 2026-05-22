import tkinter as tk
import random

# Функция для генерации случайного цвета в формате #RRGGBB
def random_color():
    return f"#{random.randint(0, 0xFFFFFF):06x}"

# Функция-обработчик события клика мыши
def on_click(event):
    # Выводим координаты клика в консоль
    print(f"Кликнутo в точке: x={event.x}, y={event.y}")
    # Рисуем круг радиусом 20 пикселей с центром в точке клика
    canvas.create_oval(
        event.x - 20, event.y - 20,
        event.x + 20, event.y + 20,
        fill=random_color(), outline=""
    )

# Создаём окно
root = tk.Tk()
root.title("Обработка событий мыши")

# Создаём холст
canvas = tk.Canvas(root, width=600, height=400, bg='white')
canvas.pack()

# Привязываем обработчик к событию клика левой кнопкой мыши
canvas.bind("<Button-1>", on_click)

# Запускаем окно
root.mainloop()