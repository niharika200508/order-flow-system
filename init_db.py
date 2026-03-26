import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# Products
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT,
    price REAL
)
""")

# Orders
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    total REAL,
    prediction INTEGER
)
""")

# Insert sample products
cursor.execute("INSERT INTO products VALUES (1, 'Book', 100)")
cursor.execute("INSERT INTO products VALUES (2, 'Phone', 500)")

conn.commit()
conn.close()

print("Database ready!")