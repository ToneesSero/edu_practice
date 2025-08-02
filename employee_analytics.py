# employee_analytics_window.py
import tkinter as tk
from tkinter import messagebox
import sqlite3

DB_NAME = "sales.db"

class EmployeeAnalyticsWindow(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Аналитика по сотрудникам")
        self.geometry("400x200")
        self.resizable(False, False)

        result = self.get_top_employee()
        if result:
            employee_name, total_sales = result
            text = f"Самый успешный сотрудник:\n\n{employee_name}\n\nПродано всего: {total_sales} шт."
        else:
            text = "Нет данных о продажах сотрудников."
        tk.Label(self, text=text, font=("Arial", 14), justify="center").pack(expand=True)

    def get_top_employee(self):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT e.name, te.total_sales
            FROM top_employee te
            JOIN employee e ON e.id = te.employee_id
            LIMIT 1
        """)
        row = cursor.fetchone()
        conn.close()
        return row
