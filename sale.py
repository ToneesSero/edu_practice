# sale_window.py
import tkinter as tk
from tkinter import messagebox, simpledialog
import sqlite3
from datetime import datetime

DB_NAME = "sales.db"

class SaleWindow(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Продажи")
        self.geometry("700x500")
        self.resizable(False, False)

        # Поиск по дате
        tk.Label(self, text="Поиск по дате (ГГГГ-ММ-ДД):").pack(pady=3)
        self.search_entry = tk.Entry(self, width=40)
        self.search_entry.pack(pady=2)
        tk.Button(self, text="Найти", command=self.search_sales).pack(pady=2)

        # Список продаж
        self.sale_listbox = tk.Listbox(self, width=100)
        self.sale_listbox.pack(pady=10)
        self.sale_listbox.bind('<Double-Button-1>', self.edit_sale)

        # Кнопки действий
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=5)
        tk.Button(btn_frame, text="Добавить", command=self.add_sale).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Удалить", command=self.delete_sale).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Обновить список", command=self.load_sales).grid(row=0, column=2, padx=5)

        self.load_sales()

    def get_connection(self):
        return sqlite3.connect(DB_NAME)

    def load_sales(self):
        self.sale_listbox.delete(0, tk.END)
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT s.id, b.name, s.sale_date, e.name, p.name, s.quantity
            FROM sale s
            LEFT JOIN buyer b ON s.buyer_id = b.id
            LEFT JOIN employee e ON s.employee_id = e.id
            LEFT JOIN product p ON s.product_id = p.id
        ''')
        for row in cursor.fetchall():
            self.sale_listbox.insert(
                tk.END, f"ID: {row[0]}, Закупщик: {row[1]}, Дата: {row[2]}, Сотрудник: {row[3]}, Товар: {row[4]}, Кол-во: {row[5]}"
            )
        conn.close()

    def search_sales(self):
        date_query = self.search_entry.get().strip()
        self.sale_listbox.delete(0, tk.END)
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT s.id, b.name, s.sale_date, e.name, p.name, s.quantity
            FROM sale s
            LEFT JOIN buyer b ON s.buyer_id = b.id
            LEFT JOIN employee e ON s.employee_id = e.id
            LEFT JOIN product p ON s.product_id = p.id
            WHERE s.sale_date LIKE ?
        ''', ('%' + date_query + '%',))
        for row in cursor.fetchall():
            self.sale_listbox.insert(
                tk.END, f"ID: {row[0]}, Закупщик: {row[1]}, Дата: {row[2]}, Сотрудник: {row[3]}, Товар: {row[4]}, Кол-во: {row[5]}"
            )
        conn.close()

    def add_sale(self):
        # Получаем списки
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name FROM buyer")
        buyers = cursor.fetchall()
        cursor.execute("SELECT id, name FROM employee")
        employees = cursor.fetchall()
        cursor.execute("SELECT id, name FROM product")
        products = cursor.fetchall()
        conn.close()

        if not (buyers and employees and products):
            messagebox.showerror("Ошибка", "Добавьте хотя бы одного сотрудника, товар и закупщика!")
            return

        # Выпадающие списки через askstring — костыльно, но для учебной задачи нормально
        buyer_choices = [f"{b[0]}: {b[1]}" for b in buyers]
        employee_choices = [f"{e[0]}: {e[1]}" for e in employees]
        product_choices = [f"{p[0]}: {p[1]}" for p in products]

        buyer_str = simpledialog.askstring("Покупатель", "Выберите покупателя:\n" + "\n".join(buyer_choices))
        if not buyer_str:
            return
        try:
            buyer_id = int(buyer_str.split(":")[0])
        except:
            messagebox.showerror("Ошибка", "Некорректный ввод покупателя")
            return

        employee_str = simpledialog.askstring("Сотрудник", "Выберите сотрудника:\n" + "\n".join(employee_choices))
        if not employee_str:
            return
        try:
            employee_id = int(employee_str.split(":")[0])
        except:
            messagebox.showerror("Ошибка", "Некорректный ввод сотрудника")
            return

        product_str = simpledialog.askstring("Товар", "Выберите товар:\n" + "\n".join(product_choices))
        if not product_str:
            return
        try:
            product_id = int(product_str.split(":")[0])
        except:
            messagebox.showerror("Ошибка", "Некорректный ввод товара")
            return

        sale_date = simpledialog.askstring("Дата продажи", "Введите дату (ГГГГ-ММ-ДД):", initialvalue=datetime.now().strftime("%Y-%m-%d"))
        if not sale_date:
            return

        try:
            quantity = int(simpledialog.askstring("Количество", "Введите количество:"))
        except Exception:
            messagebox.showerror("Ошибка", "Количество должно быть числом")
            return

        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO sale (buyer_id, sale_date, employee_id, product_id, quantity)
            VALUES (?, ?, ?, ?, ?)
        ''', (buyer_id, sale_date, employee_id, product_id, quantity))
        conn.commit()
        conn.close()
        self.load_sales()
        messagebox.showinfo("Успех", "Продажа добавлена!")

    def edit_sale(self, event):
        selection = self.sale_listbox.curselection()
        if not selection:
            return
        value = self.sale_listbox.get(selection[0])
        sale_id = int(value.split(",")[0].split(":")[1].strip())

        # Получаем старые данные
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT buyer_id, sale_date, employee_id, product_id, quantity FROM sale WHERE id = ?", (sale_id,))
        sale = cursor.fetchone()

        cursor.execute("SELECT id, name FROM buyer")
        buyers = cursor.fetchall()
        cursor.execute("SELECT id, name FROM employee")
        employees = cursor.fetchall()
        cursor.execute("SELECT id, name FROM product")
        products = cursor.fetchall()
        conn.close()

        if not sale:
            return

        # Повторяем логику как в add_sale
        buyer_choices = [f"{b[0]}: {b[1]}" for b in buyers]
        employee_choices = [f"{e[0]}: {e[1]}" for e in employees]
        product_choices = [f"{p[0]}: {p[1]}" for p in products]

        buyer_str = simpledialog.askstring("Покупатель", "Выберите покупателя:\n" + "\n".join(buyer_choices), initialvalue=f"{sale[0]}:")
        if not buyer_str:
            return
        try:
            buyer_id = int(buyer_str.split(":")[0])
        except:
            messagebox.showerror("Ошибка", "Некорректный ввод покупателя")
            return

        employee_str = simpledialog.askstring("Сотрудник", "Выберите сотрудника:\n" + "\n".join(employee_choices), initialvalue=f"{sale[2]}:")
        if not employee_str:
            return
        try:
            employee_id = int(employee_str.split(":")[0])
        except:
            messagebox.showerror("Ошибка", "Некорректный ввод сотрудника")
            return

        product_str = simpledialog.askstring("Товар", "Выберите товар:\n" + "\n".join(product_choices), initialvalue=f"{sale[3]}:")
        if not product_str:
            return
        try:
            product_id = int(product_str.split(":")[0])
        except:
            messagebox.showerror("Ошибка", "Некорректный ввод товара")
            return

        sale_date = simpledialog.askstring("Дата продажи", "Введите дату (ГГГГ-ММ-ДД):", initialvalue=sale[1])
        if not sale_date:
            return

        try:
            quantity = int(simpledialog.askstring("Количество", "Введите количество:", initialvalue=sale[4]))
        except Exception:
            messagebox.showerror("Ошибка", "Количество должно быть числом")
            return

        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE sale SET buyer_id=?, sale_date=?, employee_id=?, product_id=?, quantity=?
            WHERE id=?
        ''', (buyer_id, sale_date, employee_id, product_id, quantity, sale_id))
        conn.commit()
        conn.close()
        self.load_sales()
        messagebox.showinfo("Успех", "Продажа изменена!")

    def delete_sale(self):
        selection = self.sale_listbox.curselection()
        if not selection:
            return
        value = self.sale_listbox.get(selection[0])
        sale_id = int(value.split(",")[0].split(":")[1].strip())
        if messagebox.askyesno("Удалить", "Удалить эту продажу?"):
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM sale WHERE id = ?", (sale_id,))
            conn.commit()
            conn.close()
            self.load_sales()
            messagebox.showinfo("Удалено", "Продажа удалена!")

