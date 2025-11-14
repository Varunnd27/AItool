import sqlite3

# Connect to database
conn = sqlite3.connect('CURSOR/ecommerce.db')
cursor = conn.cursor()

# Join query: products, categories, and orders
query = '''
SELECT
    p.id AS product_id,
    p.name AS product_name,
    p.price,
    c.name AS category_name,
    COALESCE(SUM(o.quantity), 0) AS total_quantity_ordered
FROM
    products p
LEFT JOIN
    categories c ON p.category_id = c.id
LEFT JOIN
    orders o ON p.id = o.product_id
GROUP BY
    p.id, p.name, p.price, c.name
ORDER BY
    p.id
'''

cursor.execute(query)
results = cursor.fetchall()

print("Product Sales Summary (Joining products, categories, and orders):")
print("-" * 80)
print(f"{'ID':<3} {'Product Name':<30} {'Price':<8} {'Category':<18} {'Qty Ordered':<12}")
print("-" * 80)
for row in results:
    print(f"{row[0]:<3} {row[1]:<30} {row[2]:<8.2f} {row[3]:<18} {row[4]:<12}")

conn.close()
