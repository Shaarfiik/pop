import tkinter as tk

# Создаём окно
root = tk.Tk()
root.title("Простые фигуры")

# Создаём холст
canvas = tk.Canvas(root, width=400, height=300, bg='white')
canvas.pack()

# Рисуем прямоугольник
# fill — цвет заливки, outline — цвет контура, width — толщина контура
canvas.create_rectangle(50, 50, 150, 100, fill='lightblue', outline='blue', width=3)

# Рисуем круг (овал, у которого ширина и высота равны)
canvas.create_oval(200, 50, 300, 150, fill='lightgreen', outline='green', width=3)

# Запускаем окно
root.mainloop()