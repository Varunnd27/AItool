import sqlite3

# Connect to database
conn = sqlite3.connect('CURSOR/ecommerce.db')
cursor = conn.cursor()

# Create categories table
cursor.execute('''
CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
)
''')

# Insert categories
categories = [
    (1, 'Electronics'),
    (2, 'Clothing'),
    (3, 'Home & Kitchen'),
    (4, 'Sports & Outdoors'),
    (5, 'Accessories')
]
cursor.executemany('INSERT OR IGNORE INTO categories (id, name) VALUES (?, ?)', categories)

# Update products table to add category_id foreign key
cursor.execute('ALTER TABLE products ADD COLUMN category_id INTEGER REFERENCES categories(id)')

# Update existing products with category_id
cursor.execute('UPDATE products SET category_id = 1 WHERE category = "Electronics"')
cursor.execute('UPDATE products SET category_id = 2 WHERE category = "Clothing"')
cursor.execute('UPDATE products SET category_id = 3 WHERE category = "Home & Kitchen"')
cursor.execute('UPDATE products SET category_id = 4 WHERE category = "Sports & Outdoors"')
cursor.execute('UPDATE products SET category_id = 5 WHERE category = "Accessories"')

# Create orders table
cursor.execute('''
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    product_id INTEGER REFERENCES products(id),
    quantity INTEGER NOT NULL,
    order_date TEXT NOT NULL
)
''')

# Insert sample orders
orders = [
    (1, 1, 2, '2023-10-01'),
    (2, 2, 5, '2023-10-02'),
    (3, 3, 1, '2023-10-03'),
    (4, 4, 3, '2023-10-04'),
    (5, 5, 4, '2023-10-05'),
    (6, 1, 1, '2023-10-06'),
    (7, 3, 2, '2023-10-07')
]
cursor.executemany('INSERT OR IGNORE INTO orders (id, product_id, quantity, order_date) VALUES (?, ?, ?, ?)', orders)

conn.commit()
conn.close()

print("Tables and data added successfully.")
