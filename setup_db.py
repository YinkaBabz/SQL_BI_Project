import sqlite3
import random
from datetime import datetime, timedelta

# Database connection
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

# Drop old table (if exists) and create new one
cursor.execute("DROP TABLE IF EXISTS sales")
cursor.execute("""
CREATE TABLE sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    product TEXT NOT NULL,
    region TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price REAL NOT NULL
)
""")

# Sample data pools
products = ["Laptop", "Smartphone", "Tablet", "Monitor", "Headphones"]
regions = ["North", "South", "East", "West"]

# Generate 100 rows of data
today = datetime.today()
for _ in range(100):
    date = today - timedelta(days=random.randint(0, 365))
    product = random.choice(products)
    region = random.choice(regions)
    quantity = random.randint(1, 20)
    unit_price = round(random.uniform(100, 2000), 2)

    cursor.execute("""
        INSERT INTO sales (date, product, region, quantity, unit_price)
        VALUES (?, ?, ?, ?, ?)
    """, (date.strftime("%Y-%m-%d"), product, region, quantity, unit_price))

conn.commit()
conn.close()
print("Database setup complete with 100 rows of sample sales data.")