import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Load data from database
conn = sqlite3.connect("sales.db")
df = pd.read_sql_query("SELECT * FROM sales", conn)
conn.close()

# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])

# Add a 'total' column (quantity * unit_price)
df["total"] = df["quantity"] * df["unit_price"]

# --- Sales by Region ---
region_sales = df.groupby("region")["total"].sum()
region_sales.plot(kind="bar", title="Total Sales by Region", ylabel="Sales ($)")
plt.tight_layout()
plt.show()

# --- Sales by Product ---
product_sales = df.groupby("product")["total"].sum()
product_sales.plot(kind="bar", title="Total Sales by Product", ylabel="Sales ($)")
plt.tight_layout()
plt.show()

# --- Monthly Sales Trend ---
monthly_sales = df.set_index("date").resample("M")["total"].sum()
monthly_sales.plot(kind="line", marker="o", title="Monthly Sales Trend", ylabel="Sales ($)")
plt.tight_layout()
plt.show()