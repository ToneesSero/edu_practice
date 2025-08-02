# db_setup.py
import sqlite3

# Создаём и подключаемся к БД
conn = sqlite3.connect('sales.db')
cursor = conn.cursor()

# Сотрудники
cursor.execute('''
CREATE TABLE IF NOT EXISTS employee (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    experience INTEGER,
    name TEXT
)
''')

# Товары
cursor.execute('''
CREATE TABLE IF NOT EXISTS product (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    description TEXT
)
''')

# Закупщики
cursor.execute('''
CREATE TABLE IF NOT EXISTS buyer (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    phone TEXT
)
''')

# Продажи товаров
cursor.execute('''
CREATE TABLE IF NOT EXISTS sale (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    buyer_id INTEGER,
    sale_date TEXT,
    employee_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY (buyer_id) REFERENCES buyer(id),
    FOREIGN KEY (employee_id) REFERENCES employee(id),
    FOREIGN KEY (product_id) REFERENCES product(id)
)
''')

# View для самого популярного товара
cursor.execute('''
CREATE VIEW IF NOT EXISTS most_popular_product AS
SELECT product_id, SUM(quantity) AS total_sales
FROM sale
GROUP BY product_id
ORDER BY total_sales DESC
LIMIT 1
''')

# View для самого успешного сотрудника
cursor.execute('''
CREATE VIEW IF NOT EXISTS top_employee AS
SELECT employee_id, SUM(quantity) AS total_sales
FROM sale
GROUP BY employee_id
ORDER BY total_sales DESC
LIMIT 1
''')

print("База данных и представления успешно созданы!")

conn.commit()
conn.close()
