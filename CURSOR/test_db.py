import sqlite3
import os

# Check if database file exists
db_path = 'CURSOR/ecommerce.db'
if not os.path.exists(db_path):
    print("Database file not found.")
    exit(1)

# Connect to database
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Check table structure
cursor.execute("PRAGMA table_info(products)")
columns = cursor.fetchall()
print("Table structure:")
for col in columns:
    print(f"  {col[1]}: {col[2]}")

# Count records
cursor.execute("SELECT COUNT(*) FROM products")
count = cursor.fetchone()[0]
print(f"\nTotal records: {count}")

# Fetch and display all records
cursor.execute("SELECT * FROM products")
records = cursor.fetchall()
print("\nRecords:")
for record in records:
    print(f"  ID: {record[0]}, Name: {record[1]}, Price: {record[2]}, Category: {record[3]}, Description: {record[4]}")

# Check for duplicates (assuming id is unique)
cursor.execute("SELECT id, COUNT(*) FROM products GROUP BY id HAVING COUNT(*) > 1")
duplicates = cursor.fetchall()
if duplicates:
    print(f"\nDuplicates found: {duplicates}")
else:
    print("\nNo duplicates found.")

conn.close()
print("\nTesting completed.")
