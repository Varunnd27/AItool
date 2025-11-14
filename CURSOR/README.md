# E-Commerce Data Project

This project demonstrates generating synthetic e-commerce data, ingesting it into a SQLite database, and performing join queries across multiple tables.

## Files Overview

### Data Files
- `product1.json` to `product5.json`: Individual JSON files containing synthetic e-commerce product data (id, name, price, category, description).

### Scripts
- `ingest_data.py`: Python script to create the SQLite database and populate the `products` table from the JSON files.
- `test_db.py`: Script to validate the database structure, record count, and data integrity.
- `setup_joins.py`: Adds `categories` and `orders` tables, establishes foreign key relationships, and inserts sample order data.
- `join_query.py`: Executes a join query across `products`, `categories`, and `orders` tables to generate a product sales summary.

### Database
- `ecommerce.db`: SQLite database file containing:
  - `products` table: Product information with category_id foreign key.
  - `categories` table: Category names.
  - `orders` table: Sample order data linked to products.

## How to Use

1. **Ingest Data**: Run `python CURSOR/ingest_data.py` to create the database and populate products.
2. **Setup Joins**: Run `python CURSOR/setup_joins.py` to add categories and orders tables with sample data.
3. **Run Join Query**: Execute `python CURSOR/join_query.py` to see the joined results showing product details with category names and total quantities ordered.
4. **Test Database**: Use `python CURSOR/test_db.py` to verify database integrity.

## Sample Output

The join query produces a summary like:

```
Product Sales Summary (Joining products, categories, and orders):
--------------------------------------------------------------------------------
ID  Product Name                   Price    Category           Qty Ordered
--------------------------------------------------------------------------------
1   Wireless Bluetooth Headphones  79.99    Electronics        3
2   Organic Cotton T-Shirt         24.99    Clothing           5
3   Stainless Steel Water Bottle   19.99    Home & Kitchen     3
4   Yoga Mat                       34.99    Sports & Outdoors  3
5   Smartphone Case                14.99    Accessories        4
```

## Requirements

- Python 3.x
- SQLite (built-in with Python)

## Notes

- The database uses foreign key constraints for data integrity.
- Sample order data is synthetic and for demonstration purposes.
- All scripts assume execution from the project root directory.
