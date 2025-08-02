# employee_window.py
import tkinter as tk
from tkinter import messagebox, simpledialog
import sqlite3

DB_NAME = "sales.db"

class EmployeeWindow(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Сотрудники")
        self.geometry("500x400")
        self.resizable(False, False)

        # Поле поиска
        tk.Label(self, text="Поиск по имени:").pack(pady=3)
        self.search_entry = tk.Entry(self, width=40)
        self.search_entry.pack(pady=2)
        tk.Button(self, text="Найти", command=self.search_employee).pack(pady=2)

        # Таблица сотрудников
        self.employee_listbox = tk.Listbox(self, width=70)
        self.employee_listbox.pack(pady=10)
        self.employee_listbox.bind('<Double-Button-1>', self.edit_employee)

        # Кнопки действий
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=5)
        tk.Button(btn_frame, text="Добавить", command=self.add_employee).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Удалить", command=self.delete_employee).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Обновить список", command=self.load_employees).grid(row=0, column=2, padx=5)

        self.load_employees()

    def get_connection(self):
        return sqlite3.connect(DB_NAME)

    def load_employees(self):
        self.employee_listbox.delete(0, tk.END)
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, experience FROM employee")
        for row in cursor.fetchall():
            self.employee_listbox.insert(tk.END, f"ID: {row[0]}, Имя: {row[1]}, Стаж: {row[2]} лет")
        conn.close()

    def search_employee(self):
        query = self.search_entry.get().strip()
        self.employee_listbox.delete(0, tk.END)
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, experience FROM employee WHERE name LIKE ?", ('%' + query + '%',))
        for row in cursor.fetchall():
            self.employee_listbox.insert(tk.END, f"ID: {row[0]}, Имя: {row[1]}, Стаж: {row[2]} лет")
        conn.close()

    def add_employee(self):
        name = simpledialog.askstring("Добавить", "Введите имя сотрудника:")
        if not name:
            return
        try:
            experience = int(simpledialog.askstring("Добавить", "Введите стаж (лет):"))
        except Exception:
            messagebox.showerror("Ошибка", "Стаж должен быть числом")
            return
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO employee (name, experience) VALUES (?, ?)", (name, experience))
        conn.commit()
        conn.close()
        self.load_employees()
        messagebox.showinfo("Успех", "Сотрудник добавлен!")

    def edit_employee(self, event):
        selection = self.employee_listbox.curselection()
        if not selection:
            return
        value = self.employee_listbox.get(selection[0])
        emp_id = int(value.split(",")[0].split(":")[1].strip())
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name, experience FROM employee WHERE id = ?", (emp_id,))
        emp = cursor.fetchone()
        conn.close()
        if emp:
            new_name = simpledialog.askstring("Редактировать", "Введите новое имя:", initialvalue=emp[0])
            if not new_name:
                return
            try:
                new_exp = int(simpledialog.askstring("Редактировать", "Введите новый стаж (лет):", initialvalue=emp[1]))
            except Exception:
                messagebox.showerror("Ошибка", "Стаж должен быть числом")
                return
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("UPDATE employee SET name = ?, experience = ? WHERE id = ?", (new_name, new_exp, emp_id))
            conn.commit()
            conn.close()
            self.load_employees()
            messagebox.showinfo("Успех", "Сотрудник изменён!")

    def delete_employee(self):
        selection = self.employee_listbox.curselection()
        if not selection:
            return
        value = self.employee_listbox.get(selection[0])
        emp_id = int(value.split(",")[0].split(":")[1].strip())
        if messagebox.askyesno("Удалить", "Удалить этого сотрудника?"):
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM employee WHERE id = ?", (emp_id,))
            conn.commit()
            conn.close()
            self.load_employees()
            messagebox.showinfo("Удалено", "Сотрудник удалён!")
