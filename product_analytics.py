# product_analytics_window.py
import tkinter as tk
from tkinter import messagebox
import sqlite3

DB_NAME = "sales.db"

class ProductAnalyticsWindow(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Аналитика по товарам")
        self.geometry("400x200")
        self.resizable(False, False)

        result = self.get_most_popular_product()
        if result:
            product_name, total_sales = result
            text = f"Самый популярный товар:\n\n{product_name}\n\nВсего продано: {total_sales} шт."
        else:
            text = "Нет данных о продажах."
        tk.Label(self, text=text, font=("Arial", 14), justify="center").pack(expand=True)

    def get_most_popular_product(self):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT p.name, mp.total_sales
            FROM most_popular_product mp
            JOIN product p ON p.id = mp.product_id
            LIMIT 1
        """)
        row = cursor.fetchone()
        conn.close()
        return row
