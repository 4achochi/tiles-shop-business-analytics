
import sqlite3
import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = PROJECT_DIR / "data" / "tile_shop.db"
SQL_PATH = PROJECT_DIR / "sql" / "business_queries.sql"

OUTPUT_DIR = PROJECT_DIR / "outputs" / "sql_results"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Connect to database
connection = sqlite3.connect(DATABASE_PATH)

# Read SQL queries
with open(SQL_PATH, "r", encoding="utf-8") as file:
    sql_content = file.read()

queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

# Execute queries
print("\nTILE SHOP SQL BUSINESS ANALYTICS")

for number, query in enumerate(queries, start=1):

    if not any(
        line.strip() and not line.strip().startswith("--")
        for line in query.splitlines()
    ):
        continue

    print(f"\n========== QUERY {number} ==========")

    result = pd.read_sql_query(query, connection)

    print(result.to_string(index=False))

    result.to_csv(
        OUTPUT_DIR / f"query_{number}_results.csv",
        index=False
    )

connection.close()

print("\nSQL ANALYSIS COMPLETED SUCCESSFULLY")
