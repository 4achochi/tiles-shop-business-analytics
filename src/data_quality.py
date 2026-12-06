
import pandas as pd
import numpy as np
from pathlib import Path

# -----------------------------------------
# 1. LOAD PROJECT DATA
# -----------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw"

sales = pd.read_csv(DATA_DIR / "sales.csv")
products = pd.read_csv(DATA_DIR / "products.csv")
customers = pd.read_csv(DATA_DIR / "customers.csv")
branches = pd.read_csv(DATA_DIR / "branches.csv")

# -----------------------------------------
# 2. GENERAL DATASET INFORMATION
# -----------------------------------------

datasets = {
    "Sales": sales,
    "Products": products,
    "Customers": customers,
    "Branches": branches
}

print("\n========== DATASET DIMENSIONS ==========")

for name, df in datasets.items():
    print(f"\n{name}")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

# -----------------------------------------
# 3. MISSING VALUE ANALYSIS
# -----------------------------------------

print("\n========== MISSING VALUES ==========")

for name, df in datasets.items():
    print(f"\n{name}")
    print(df.isnull().sum())

# -----------------------------------------
# 4. DUPLICATE ANALYSIS
# -----------------------------------------

print("\n========== DUPLICATE ANALYSIS ==========")

for name, df in datasets.items():
    print(f"\n{name}")
    print("Duplicate rows:", df.duplicated().sum())

# Check unique identifiers
print("\n========== DUPLICATE IDS ==========")

print("Sales transaction IDs:",
      sales["transaction_id"].duplicated().sum())

print("Customer IDs:",
      customers["customer_id"].duplicated().sum())

print("Product IDs:",
      products["product_id"].duplicated().sum())

print("Branch IDs:",
      branches["branch_id"].duplicated().sum())

# -----------------------------------------
# 5. DATA TYPES
# -----------------------------------------

print("\n========== DATA TYPES ==========")

for name, df in datasets.items():
    print(f"\n{name}")
    print(df.dtypes)

# -----------------------------------------
# 6. FINANCIAL VALIDATION
# -----------------------------------------

print("\n========== FINANCIAL VALIDATION ==========")

expected_revenue = (
    sales["quantity"] * sales["unit_price"]
    * (1 - sales["discount_rate"])
)

expected_cost = (
    sales["quantity"] * sales["unit_cost"]
)

expected_profit = expected_revenue - expected_cost

print(
    "Incorrect revenue calculations:",
    (~np.isclose(sales["revenue"], expected_revenue)).sum()
)

print(
    "Incorrect cost calculations:",
    (~np.isclose(sales["total_cost"], expected_cost)).sum()
)

print(
    "Incorrect profit calculations:",
    (~np.isclose(sales["profit"], expected_profit)).sum()
)

# -----------------------------------------
# 7. BUSINESS RULE VALIDATION
# -----------------------------------------

print("\n========== BUSINESS RULE CHECKS ==========")

print(
    "Non-positive quantities:",
    (sales["quantity"] <= 0).sum()
)

print(
    "Negative revenue:",
    (sales["revenue"] < 0).sum()
)

print(
    "Negative profit:",
    (sales["profit"] < 0).sum()
)

print(
    "Invalid discount rates:",
    (~sales["discount_rate"].between(0, 1)).sum()
)

print(
    "Invalid sale dates:",
    pd.to_datetime(sales["sale_date"], errors="coerce").isna().sum()
)

# -----------------------------------------
# 8. FOREIGN KEY VALIDATION
# -----------------------------------------

print("\n========== RELATIONSHIP VALIDATION ==========")

print(
    "Unknown customer IDs:",
    (~sales["customer_id"].isin(customers["customer_id"])).sum()
)

print(
    "Unknown product IDs:",
    (~sales["product_id"].isin(products["product_id"])).sum()
)

print(
    "Unknown branch IDs:",
    (~sales["branch_id"].isin(branches["branch_id"])).sum()
)

# -----------------------------------------
# 9. DESCRIPTIVE STATISTICS
# -----------------------------------------

print("\n========== SALES STATISTICS ==========")

print(sales[
    ["quantity", "unit_price", "revenue", "profit"]
].describe())

print("\nDATA QUALITY ASSESSMENT COMPLETED")

