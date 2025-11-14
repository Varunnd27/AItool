import sqlite3
import json
import os

# Connect to SQLite database (creates if doesn't exist)
conn = sqlite3.connect('CURSOR/ecommerce.db')
cursor = conn.cursor()

# Create products table
cursor.execute('''
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    category TEXT NOT NULL,
    description TEXT NOT NULL
)
''')

# Function to insert data from JSON file
def insert_product_from_json(file_path):
    with open(file_path, 'r') as f:
        data = json.load(f)
        cursor.execute('''
        INSERT INTO products (id, name, price, category, description)
        VALUES (?, ?, ?, ?, ?)
        ''', (data['id'], data['name'], data['price'], data['category'], data['description']))

# Insert data from each JSON file
for i in range(1, 6):
    file_path = f'CURSOR/product{i}.json'
    if os.path.exists(file_path):
        insert_product_from_json(file_path)
    else:
        print(f"File {file_path} not found.")

# Commit and close
conn.commit()
conn.close()

print("Data ingested successfully into ecommerce.db")
