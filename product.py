# product_window.py
import tkinter as tk
from tkinter import messagebox, simpledialog
import sqlite3

DB_NAME = "sales.db"

class ProductWindow(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Товары")
        self.geometry("500x400")
        self.resizable(False, False)

        # Поле поиска
        tk.Label(self, text="Поиск по названию:").pack(pady=3)
        self.search_entry = tk.Entry(self, width=40)
        self.search_entry.pack(pady=2)
        tk.Button(self, text="Найти", command=self.search_product).pack(pady=2)

        # Список товаров
        self.product_listbox = tk.Listbox(self, width=70)
        self.product_listbox.pack(pady=10)
        self.product_listbox.bind('<Double-Button-1>', self.edit_product)

        # Кнопки действий
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=5)
        tk.Button(btn_frame, text="Добавить", command=self.add_product).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Удалить", command=self.delete_product).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Обновить список", command=self.load_products).grid(row=0, column=2, padx=5)

        self.load_products()

    def get_connection(self):
        return sqlite3.connect(DB_NAME)

    def load_products(self):
        self.product_listbox.delete(0, tk.END)
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, description FROM product")
        for row in cursor.fetchall():
            self.product_listbox.insert(
                tk.END, f"ID: {row[0]}, Название: {row[1]}, Описание: {row[2]}"
            )
        conn.close()

    def search_product(self):
        query = self.search_entry.get().strip()
        self.product_listbox.delete(0, tk.END)
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, description FROM product WHERE name LIKE ?", ('%' + query + '%',))
        for row in cursor.fetchall():
            self.product_listbox.insert(
                tk.END, f"ID: {row[0]}, Название: {row[1]}, Описание: {row[2]}"
            )
        conn.close()

    def add_product(self):
        name = simpledialog.askstring("Добавить", "Введите название товара:")
        if not name:
            return
        description = simpledialog.askstring("Добавить", "Введите описание товара:")
        if description is None:
            description = ""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO product (name, description) VALUES (?, ?)", (name, description))
        conn.commit()
        conn.close()
        self.load_products()
        messagebox.showinfo("Успех", "Товар добавлен!")

    def edit_product(self, event):
        selection = self.product_listbox.curselection()
        if not selection:
            return
        value = self.product_listbox.get(selection[0])
        prod_id = int(value.split(",")[0].split(":")[1].strip())
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name, description FROM product WHERE id = ?", (prod_id,))
        prod = cursor.fetchone()
        conn.close()
        if prod:
            new_name = simpledialog.askstring("Редактировать", "Введите новое название:", initialvalue=prod[0])
            if not new_name:
                return
            new_desc = simpledialog.askstring("Редактировать", "Введите новое описание:", initialvalue=prod[1])
            if new_desc is None:
                new_desc = ""
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("UPDATE product SET name = ?, description = ? WHERE id = ?", (new_name, new_desc, prod_id))
            conn.commit()
            conn.close()
            self.load_products()
            messagebox.showinfo("Успех", "Товар изменён!")

    def delete_product(self):
        selection = self.product_listbox.curselection()
        if not selection:
            return
        value = self.product_listbox.get(selection[0])
        prod_id = int(value.split(",")[0].split(":")[1].strip())
        if messagebox.askyesno("Удалить", "Удалить этот товар?"):
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM product WHERE id = ?", (prod_id,))
            conn.commit()
            conn.close()
            self.load_products()
            messagebox.showinfo("Удалено", "Товар удалён!")
