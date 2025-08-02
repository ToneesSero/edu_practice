# main.py
import tkinter as tk
from tkinter import messagebox

# Импортируем модули для окон (их будем писать после этого файла)
from employee import EmployeeWindow
from product import ProductWindow
from buyer import BuyerWindow
from sale import SaleWindow
from product_analytics import ProductAnalyticsWindow
from employee_analytics import EmployeeAnalyticsWindow

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Система учёта продаж")
        self.geometry("350x450")

        # Левая панель с кнопками (в столбик)
        self.menu_frame = tk.Frame(self)
        self.menu_frame.pack(side=tk.TOP, fill=tk.BOTH, padx=20, pady=20, expand=True)

        # Кнопки для перехода к таблицам
        tk.Label(self.menu_frame, text="Меню", font=("Arial", 16)).pack(pady=5)

        tk.Button(self.menu_frame, text="Сотрудники", width=20,
                  command=self.open_employee_window).pack(pady=4)
        tk.Button(self.menu_frame, text="Товары", width=20,
                  command=self.open_product_window).pack(pady=4)
        tk.Button(self.menu_frame, text="Закупщики", width=20,
                  command=self.open_buyer_window).pack(pady=4)
        tk.Button(self.menu_frame, text="Продажи", width=20,
                  command=self.open_sale_window).pack(pady=4)
        # Кнопки аналитики
        tk.Label(self.menu_frame, text="Аналитика", font=("Arial", 14)).pack(pady=(20,5))
        tk.Button(self.menu_frame, text="Аналитика товара", width=20,
                  command=self.open_product_analytics).pack(pady=4)
        tk.Button(self.menu_frame, text="Аналитика сотрудников", width=20,
                  command=self.open_employee_analytics).pack(pady=4)

    # Функции для открытия окон (пока просто messagebox, дальше будут импорты)
    def open_employee_window(self):
        EmployeeWindow(self)

    def open_product_window(self):
        ProductWindow(self)

    def open_buyer_window(self):
        BuyerWindow(self)

    def open_sale_window(self):
        SaleWindow(self)

    def open_product_analytics(self):
        ProductAnalyticsWindow(self)

    def open_employee_analytics(self):
        EmployeeAnalyticsWindow(self)

if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()
