import sqlite3
import pandas as pd

DATABASE_NAME = "ecommerce.db"

CSV_FILES = {
    "customers": "customers.csv",
    "products": "products.csv",
    "orders": "orders.csv",
    "order_items": "order_items.csv",
    "payments": "payments.csv"
}

# Connect to SQLite database
conn = sqlite3.connect(DATABASE_NAME)
cursor = conn.cursor()

# Drop existing tables
cursor.executescript("""
DROP TABLE IF EXISTS payments;
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;
""")

# Create tables
cursor.executescript("""
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT,
    city TEXT,
    signup_date TEXT
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    category TEXT,
    price REAL
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date TEXT,
    order_status TEXT,
    FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
);

CREATE TABLE order_items (
    order_item_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    item_price REAL,
    FOREIGN KEY(order_id) REFERENCES orders(order_id),
    FOREIGN KEY(product_id) REFERENCES products(product_id)
);

CREATE TABLE payments (
    payment_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    payment_method TEXT,
    payment_status TEXT,
    amount REAL,
    FOREIGN KEY(order_id) REFERENCES orders(order_id)
);
""")

conn.commit()

# Insert CSV data into tables
for table, file in CSV_FILES.items():
    df = pd.read_csv(file)
    df.to_sql(table, conn, if_exists="append", index=False)
    print(f"{table} inserted: {df.shape[0]} rows")

conn.close()
print("✅ SQLite database created successfully.")
