
import sqlite3
import pandas as pd
from pathlib import Path

# ==========================================
# 1. DEFINE PROJECT PATHS
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_DIR / "data" / "raw"
DATABASE_DIR = PROJECT_DIR / "data"

DATABASE_PATH = DATABASE_DIR / "tile_shop.db"

DATABASE_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================
# 2. LOAD CSV FILES
# ==========================================

sales = pd.read_csv(DATA_DIR / "sales.csv")
products = pd.read_csv(DATA_DIR / "products.csv")
customers = pd.read_csv(DATA_DIR / "customers.csv")
branches = pd.read_csv(DATA_DIR / "branches.csv")

# ==========================================
# 3. CREATE SQLITE DATABASE
# ==========================================

connection = sqlite3.connect(DATABASE_PATH)

# ==========================================
# 4. CREATE DATABASE TABLES
# ==========================================

sales.to_sql(
    "sales",
    connection,
    if_exists="replace",
    index=False
)

products.to_sql(
    "products",
    connection,
    if_exists="replace",
    index=False
)

customers.to_sql(
    "customers",
    connection,
    if_exists="replace",
    index=False
)

branches.to_sql(
    "branches",
    connection,
    if_exists="replace",
    index=False
)

# ==========================================
# 5. VERIFY TABLES
# ==========================================

cursor = connection.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table'
    AND name NOT LIKE 'sqlite_%'
""")

tables = cursor.fetchall()

print("\n========== DATABASE CREATED ==========")

for table in tables:
    table_name = table[0]

    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")

    count = cursor.fetchone()[0]

    print(f"{table_name}: {count:,} records")

# ==========================================
# 6. CLOSE CONNECTION
# ==========================================

connection.close()

print("\nDatabase successfully created!")
print("Location:", DATABASE_PATH)

