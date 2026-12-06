
import sqlite3
import pandas as pd
from pathlib import Path

# 1. Define project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = PROJECT_DIR / "data" / "tile_shop.db"
OUTPUT_DIR = PROJECT_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 2. Connect to the SQLite database
connection = sqlite3.connect(DATABASE_PATH)

# 3. Retrieve customer purchase information
query = """
SELECT
    c.customer_id,
    c.customer_name,
    c.customer_type,
    c.town,
    COUNT(s.transaction_id) AS frequency,
    SUM(s.revenue) AS monetary,
    MAX(s.sale_date) AS last_purchase
FROM customers c
JOIN sales s
    ON c.customer_id = s.customer_id
GROUP BY
    c.customer_id,
    c.customer_name,
    c.customer_type,
    c.town
"""

customers = pd.read_sql_query(query, connection)
connection.close()

# 4. Convert purchase dates to datetime
customers["last_purchase"] = pd.to_datetime(
    customers["last_purchase"]
)

# 5. Calculate recency
# Use the day after the last transaction in the dataset
analysis_date = customers["last_purchase"].max() + pd.Timedelta(days=1)

customers["recency"] = (
    analysis_date - customers["last_purchase"]
).dt.days

# 6. Calculate RFM scores
customers["R_score"] = pd.qcut(
    customers["recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
).astype(int)

customers["F_score"] = pd.qcut(
    customers["frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

customers["M_score"] = pd.qcut(
    customers["monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# 7. Calculate combined RFM score
customers["RFM_score"] = (
    customers["R_score"].astype(str)
    + customers["F_score"].astype(str)
    + customers["M_score"].astype(str)
)

# 8. Assign customer segments
def segment_customer(row):
    if row["R_score"] >= 4 and row["F_score"] >= 4 and row["M_score"] >= 4:
        return "Champions"

    elif row["R_score"] >= 3 and row["F_score"] >= 4:
        return "Loyal Customers"

    elif row["R_score"] >= 4 and row["F_score"] <= 2:
        return "New Customers"

    elif row["R_score"] <= 2 and row["F_score"] >= 3:
        return "At Risk"

    elif row["R_score"] <= 2 and row["F_score"] <= 2:
        return "Lost / Inactive"

    else:
        return "Potential Loyalists"


customers["segment"] = customers.apply(
    segment_customer,
    axis=1
)

# 9. Save detailed customer segmentation
customers.to_csv(
    OUTPUT_DIR / "customer_segmentation.csv",
    index=False
)

# 10. Summarise customer segments
segment_summary = customers.groupby("segment").agg(
    customers=("customer_id", "count"),
    total_revenue=("monetary", "sum"),
    average_spending=("monetary", "mean"),
    average_frequency=("frequency", "mean"),
    average_recency=("recency", "mean")
).reset_index()

segment_summary = segment_summary.sort_values(
    "total_revenue",
    ascending=False
)

segment_summary.to_csv(
    OUTPUT_DIR / "customer_segment_summary.csv",
    index=False
)

# 11. Display results
print("\n========== CUSTOMER SEGMENTATION ==========")
print(segment_summary.to_string(index=False))

print("\n========== CUSTOMER ANALYSIS ==========")
print(f"Customers analysed: {len(customers)}")
print(f"Total customer revenue: KSh {customers['monetary'].sum():,.2f}")

print("\nCustomer segmentation completed successfully!")

