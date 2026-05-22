import tkinter as tk
from tkinter import ttk, messagebox
import jaydebeapi

# --- НАСТРОЙКИ ПОДКЛЮЧЕНИЯ К БАЗЕ ДАННЫХ (ЗАМЕНИТЕ НА СВОИ) ---
DB_CONFIG = {
    "host": "mysql-ru-r1.joinserver.xyz",
    "port": "3306",
    "database": "s482226_NKEiVT1",
    "user": "u482226_o4qt9RiQhc",
    "password": "NMk@MLaiVKp.sK13Z26kA@6J"
}
# -----------------------------------------------------------

# Стили интерфейса (адаптируйте под цвета вашего колледжа)
BG_COLOR = "#E6F2FF"      # Светло-голубой фон
FRAME_COLOR = "#4682B4"   # Цвет морской волны (SteelBlue)
BTN_COLOR = "#003366"     # Темно-синий
TEXT_COLOR = "#FFFFFF"
TABLE_BG = "#F0F8FF"       # Цвет фона таблицы

class ClinicApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Информационная система: Учет пациентов")
        self.root.geometry("1000x700")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_COLOR)

        # Инициализация компонентов
        self.create_widgets()
        self.load_patients()

    def create_widgets(self):
        # --- Верхняя панель (Заголовок) ---
        header_frame = tk.Frame(self.root, bg=FRAME_COLOR)
        header_frame.pack(fill="x", padx=10, pady=10)

        title_label = tk.Label(header_frame, text="УЧЕТ ПАЦИЕНТОВ В КЛИНИКЕ", 
                               font=("Arial", 20, "bold"), fg=TEXT_COLOR, bg=FRAME_COLOR)
        title_label.pack()

        # --- Левая панель (Поля ввода) ---
        input_frame = tk.LabelFrame(self.root, text="Данные пациента", bg=BG_COLOR, fg="black")
        input_frame.pack(side="left", fill="y", padx=10, pady=10)

        fields = [
            ("Фамилия:", "surname"),
            ("Имя:", "name"),
            ("Отчество:", "patronymic"),
            ("Дата рождения:", "dob")
        ]

        self.entries = {}
        for text, key in fields:
            frame = tk.Frame(input_frame, bg=BG_COLOR)
            frame.pack(pady=5, fill="x")
            label = tk.Label(frame, text=text, width=15, bg=BG_COLOR)
            label.pack(side="left")
            entry = tk.Entry(frame, width=30)
            entry.pack(side="right")
            self.entries[key] = entry

        # --- Кнопки управления ---
        btn_frame = tk.Frame(input_frame, bg=BG_COLOR)
        btn_frame.pack(pady=20, fill="x")

        add_btn = tk.Button(btn_frame, text="➕ Добавить", command=self.add_patient,
                           bg=BTN_COLOR, fg=TEXT_COLOR)
        add_btn.pack(side="left", expand=True, fill="x", ipady=10, padx=5)

        edit_btn = tk.Button(btn_frame, text="✏️ Редактировать", command=self.edit_patient,
                            bg=BTN_COLOR, fg=TEXT_COLOR)
        edit_btn.pack(side="left", expand=True, fill="x", ipady=10, padx=5)

        del_btn = tk.Button(btn_frame, text="❌ Удалить", command=self.delete_patient,
                           bg="#B22222", fg="white") # Красный для удаления
        del_btn.pack(side="left", expand=True, fill="x", ipady=10, padx=5)

        clear_btn = tk.Button(btn_frame, text="🧹 Очистить поля", command=self.clear_entries,
                             bg="#A9A9A9", fg="black")
        clear_btn.pack(side="left", expand=True, fill="x", ipady=10, padx=5)

        # --- Правая панель (Таблица) ---
        table_frame = tk.LabelFrame(self.root, text="Список пациентов", bg=BG_COLOR)
        table_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        self.tree = ttk.Treeview(table_frame, columns=("id", "fio", "dob"), show='headings')
        self.tree.heading("id", text="ID")
        self.tree.heading("fio", text="ФИО")
        self.tree.heading("dob", text="Дата рождения")
        
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("fio", width=400)
        self.tree.column("dob", width=150)
        
        self.tree.pack(fill="both", expand=True)
        
        # Полоса прокрутки
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    def get_db_connection(self):
        """Устанавливает соединение с MySQL через JDBC."""
        try:
            conn = jaydebeapi.connect(
                "com.mysql.cj.jdbc.Driver",
                f"jdbc:mysql://{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}",
                {
                    "user": DB_CONFIG["user"],
                    "password": DB_CONFIG["password"]
                },
                "mysql-connector-java-8.0.33.jar" # Убедитесь, что имя файла .jar верное!
            )
            return conn
        except Exception as e:
            messagebox.showerror("Ошибка БД", f"Не удалось подключиться к базе данных:\n{str(e)}")
            return None

    def load_patients(self):
        """Загружает данные из БД в таблицу."""
        self.tree.delete(*self.tree.get_children())
        
        conn = self.get_db_connection()
        if not conn:
            return

        try:
            cursor = conn.cursor()
            
            # Проверяем существование таблицы и создаем её (если нет)
            cursor.execute("SHOW TABLES LIKE 'patients'")
            if not cursor.fetchone():
                cursor.execute("""
                    CREATE TABLE patients (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        surname VARCHAR(50) NOT NULL,
                        name VARCHAR(50) NOT NULL,
                        patronymic VARCHAR(50),
                        dob DATE
                    )
                """)
                conn.commit()
            
            cursor.execute("SELECT id, surname, name, patronymic, dob FROM patients")
            rows = cursor.fetchall()

            for row in rows:
                fio = f"{row[1]} {row[2]}"
                if row[3]:
                    fio += f" {row[3]}"
                self.tree.insert("", "end", values=(row[0], fio, row[4]))

            cursor.close()
            conn.close()

        except Exception as e:
            messagebox.showerror("Ошибка запроса", str(e))

    def add_patient(self):
        """Добавляет нового пациента в БД."""
        data = [entry.get() for entry in self.entries.values()]
        
        if not data[0] or not data[1]: # Проверяем фамилию и имя
            messagebox.showwarning("Ошибка ввода", "Пожалуйста, заполните поля 'Фамилия' и 'Имя'.")
            return

        conn = self.get_db_connection()
        if not conn:
            return

        try:
            cursor = conn.cursor()
            
            query = """
                INSERT INTO patients (surname, name, patronymic, dob)
                VALUES (%s, %s, %s, %s)
            """
            cursor.execute(query, tuple(data))
            
            conn.commit()
            cursor.close()
            conn.close()
            
            self.clear_entries()
            self.load_patients()
            
            messagebox.showinfo("Успех", "Пациент успешно добавлен в базу данных.")

        except Exception as e:
            messagebox.showerror("Ошибка добавления", str(e))

    def delete_patient(self):
        """Удаляет выбранного пациента из БД."""
        selected_item = self.tree.selection()
        
        if not selected_item:
            messagebox.showwarning("Выбор записи", "Пожалуйста, выберите пациента из списка.")
            return

        patient_id = self.tree.item(selected_item)['values'][0]
        
        confirm = messagebox.askyesno(
            title="Подтверждение удаления",
            message=f"Вы уверены, что хотите удалить пациента с ID {patient_id}?"
                    "\nЭта операция необратима."
         )
        
        if confirm:
             conn = self.get_db_connection()
             if not conn:
                 return

             try:
                 cursor = conn.cursor()
                 cursor.execute("DELETE FROM patients WHERE id = %s", (patient_id,))
                 conn.commit()
                 cursor.close()
                 conn.close()
                 
                 self.load_patients()
                 messagebox.showinfo("Успех", "Запись успешно удалена.")
             except Exception as e:
                 messagebox.showerror("Ошибка удаления", str(e))

    def edit_patient(self):
        """Редактирует данные выбранного пациента."""
        selected_item = self.tree.selection()
        
        if not selected_item:
             messagebox.showwarning("Выбор записи", "Пожалуйста, выберите пациента из списка.")
             return

        patient_id = self.tree.item(selected_item)['values'][0]
         
         # Заполняем поля ввода текущими данными для редактирования
        current_values = self.tree.item(selected_item)['values']
         # Для этого нужно было бы сделать отдельный запрос по ID для получения всех полей,
         # но для простоты примера мы просто откроем форму с текущими ФИО и ДР.
         # В реальном приложении лучше сделать отдельное окно редактирования.
         
        new_data = [entry.get() for entry in self.entries.values()]
         
        if not new_data[0] or not new_data[1]:
             messagebox.showwarning("Ошибка ввода", "Пожалуйста, заполните поля 'Фамилия' и 'Имя'.")
             return

        conn = self.get_db_connection()
        if not conn:
             return

        try:
             cursor = conn.cursor()
             
             query = """
                 UPDATE patients 
                 SET surname=%s, name=%s, patronymic=%s, dob=%s 
                 WHERE id=%s
             """
             cursor.execute(query, (*new_data, patient_id))
             
             conn.commit()
             cursor.close()
             conn.close()
             
             self.clear_entries()
             self.load_patients()
             
             messagebox.showinfo("Успех", "Данные пациента успешно обновлены.")

        except Exception as e:
             messagebox.showerror("Ошибка обновления", str(e))

    def clear_entries(self):
         """Очищает все поля ввода."""
         for entry in self.entries.values():
             entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = ClinicApp(root)
    root.mainloop()