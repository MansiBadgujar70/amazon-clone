import sqlite3

conn = sqlite3.connect("store.db")

cursor = conn.cursor()

# Products table
cursor.execute("""
CREATE TABLE IF NOT EXISTS products(
id INTEGER PRIMARY KEY,
name TEXT,
price INTEGER,
image TEXT,
rating INTEGER
)
""")

# Users table (Step 14.1)
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT,
password TEXT
)
""")

# Insert products
cursor.execute("INSERT INTO products VALUES (1,'Laptop',50000,'laptop.jpg',4)")
cursor.execute("INSERT INTO products VALUES (2,'Phone',20000,'phone.jpg',5)")
cursor.execute("INSERT INTO products VALUES (3,'Headphones',2000,'headphones.jpg',3)")
cursor.execute("INSERT INTO products VALUES (4,'Watch',3000,'watch.jpg',4)")

conn.commit()

conn.close()