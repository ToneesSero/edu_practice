# buyer_window.py
import tkinter as tk
from tkinter import messagebox, simpledialog
import sqlite3

DB_NAME = "sales.db"

class BuyerWindow(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Закупщики")
        self.geometry("600x400")
        self.resizable(False, False)

        # Поле поиска
        tk.Label(self, text="Поиск по названию:").pack(pady=3)
        self.search_entry = tk.Entry(self, width=40)
        self.search_entry.pack(pady=2)
        tk.Button(self, text="Найти", command=self.search_buyer).pack(pady=2)

        # Список закупщиков
        self.buyer_listbox = tk.Listbox(self, width=90)
        self.buyer_listbox.pack(pady=10)
        self.buyer_listbox.bind('<Double-Button-1>', self.edit_buyer)

        # Кнопки действий
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=5)
        tk.Button(btn_frame, text="Добавить", command=self.add_buyer).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Удалить", command=self.delete_buyer).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Обновить список", command=self.load_buyers).grid(row=0, column=2, padx=5)

        self.load_buyers()

    def get_connection(self):
        return sqlite3.connect(DB_NAME)

    def load_buyers(self):
        self.buyer_listbox.delete(0, tk.END)
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, email, phone FROM buyer")
        for row in cursor.fetchall():
            self.buyer_listbox.insert(
                tk.END, f"ID: {row[0]}, Название: {row[1]}, Email: {row[2]}, Телефон: {row[3]}"
            )
        conn.close()

    def search_buyer(self):
        query = self.search_entry.get().strip()
        self.buyer_listbox.delete(0, tk.END)
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, email, phone FROM buyer WHERE name LIKE ?", ('%' + query + '%',))
        for row in cursor.fetchall():
            self.buyer_listbox.insert(
                tk.END, f"ID: {row[0]}, Название: {row[1]}, Email: {row[2]}, Телефон: {row[3]}"
            )
        conn.close()

    def add_buyer(self):
        name = simpledialog.askstring("Добавить", "Введите название закупщика:")
        if not name:
            return
        email = simpledialog.askstring("Добавить", "Введите email:")
        if email is None:
            email = ""
        phone = simpledialog.askstring("Добавить", "Введите телефон:")
        if phone is None:
            phone = ""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO buyer (name, email, phone) VALUES (?, ?, ?)", (name, email, phone))
        conn.commit()
        conn.close()
        self.load_buyers()
        messagebox.showinfo("Успех", "Закупщик добавлен!")

    def edit_buyer(self, event):
        selection = self.buyer_listbox.curselection()
        if not selection:
            return
        value = self.buyer_listbox.get(selection[0])
        buyer_id = int(value.split(",")[0].split(":")[1].strip())
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name, email, phone FROM buyer WHERE id = ?", (buyer_id,))
        buyer = cursor.fetchone()
        conn.close()
        if buyer:
            new_name = simpledialog.askstring("Редактировать", "Введите новое название:", initialvalue=buyer[0])
            if not new_name:
                return
            new_email = simpledialog.askstring("Редактировать", "Введите новый email:", initialvalue=buyer[1])
            if new_email is None:
                new_email = ""
            new_phone = simpledialog.askstring("Редактировать", "Введите новый телефон:", initialvalue=buyer[2])
            if new_phone is None:
                new_phone = ""
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE buyer SET name = ?, email = ?, phone = ? WHERE id = ?",
                (new_name, new_email, new_phone, buyer_id)
            )
            conn.commit()
            conn.close()
            self.load_buyers()
            messagebox.showinfo("Успех", "Данные изменены!")

    def delete_buyer(self):
        selection = self.buyer_listbox.curselection()
        if not selection:
            return
        value = self.buyer_listbox.get(selection[0])
        buyer_id = int(value.split(",")[0].split(":")[1].strip())
        if messagebox.askyesno("Удалить", "Удалить этого закупщика?"):
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM buyer WHERE id = ?", (buyer_id,))
            conn.commit()
            conn.close()
            self.load_buyers()
            messagebox.showinfo("Удалено", "Закупщик удалён!")
