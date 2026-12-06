
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# 1. LOAD DATA
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_DIR / "data" / "raw"
OUTPUT_DIR = PROJECT_DIR / "outputs" / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sales = pd.read_csv(DATA_DIR / "sales.csv")
products = pd.read_csv(DATA_DIR / "products.csv")
customers = pd.read_csv(DATA_DIR / "customers.csv")
branches = pd.read_csv(DATA_DIR / "branches.csv")

# ==========================================
# 2. PREPARE DATA
# ==========================================

sales["sale_date"] = pd.to_datetime(sales["sale_date"])

# Combine sales with product information
df = sales.merge(products, on="product_id", suffixes=("", "_product"))

# Combine customer information
df = df.merge(customers, on="customer_id")

# Combine branch information
df = df.merge(branches, on="branch_id", suffixes=("", "_branch"))

print("\nDATASET READY FOR ANALYSIS")
print("Combined dataset shape:", df.shape)

# ==========================================
# 3. OVERALL BUSINESS PERFORMANCE
# ==========================================

total_revenue = df["revenue"].sum()
total_profit = df["profit"].sum()
total_transactions = df["transaction_id"].nunique()
total_units = df["quantity"].sum()

average_transaction = total_revenue / total_transactions

overall_margin = total_profit / total_revenue * 100

print("\n========== BUSINESS PERFORMANCE ==========")

print(f"Total Revenue: KES {total_revenue:,.2f}")
print(f"Total Profit: KES {total_profit:,.2f}")
print(f"Transactions: {total_transactions:,}")
print(f"Units Sold: {total_units:,}")
print(f"Average Transaction Value: KES {average_transaction:,.2f}")
print(f"Overall Profit Margin: {overall_margin:.2f}%")

# ==========================================
# 4. PRODUCT PERFORMANCE
# ==========================================

product_analysis = (
    df.groupby("product_name")
    .agg(
        total_revenue=("revenue", "sum"),
        total_profit=("profit", "sum"),
        units_sold=("quantity", "sum"),
        transactions=("transaction_id", "nunique")
    )
    .sort_values("total_revenue", ascending=False)
)

print("\n========== TOP 10 PRODUCTS ==========")
print(product_analysis.head(10).round(2))

# Product revenue chart

plt.figure(figsize=(12, 7))

sns.barplot(
    data=product_analysis.head(10).reset_index(),
    x="total_revenue",
    y="product_name"
)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue (KES)")
plt.ylabel("Product")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "top_products_revenue.png",
    dpi=300
)

plt.show()

# ==========================================
# 5. BRANCH PERFORMANCE
# ==========================================

branch_analysis = (
    df.groupby("branch_name")
    .agg(
        revenue=("revenue", "sum"),
        profit=("profit", "sum"),
        transactions=("transaction_id", "nunique")
    )
    .sort_values("revenue", ascending=False)
)

print("\n========== BRANCH PERFORMANCE ==========")
print(branch_analysis.round(2))

plt.figure(figsize=(9, 6))

sns.barplot(
    data=branch_analysis.reset_index(),
    x="branch_name",
    y="revenue"
)

plt.title("Revenue by Branch")
plt.xlabel("Branch")
plt.ylabel("Revenue (KES)")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "branch_revenue.png",
    dpi=300
)

plt.show()

# ==========================================
# 6. CUSTOMER ANALYSIS
# ==========================================

customer_analysis = (
    df.groupby("customer_type")
    .agg(
        revenue=("revenue", "sum"),
        profit=("profit", "sum"),
        transactions=("transaction_id", "nunique")
    )
    .sort_values("revenue", ascending=False)
)

print("\n========== CUSTOMER ANALYSIS ==========")
print(customer_analysis.round(2))

plt.figure(figsize=(9, 6))

sns.barplot(
    data=customer_analysis.reset_index(),
    x="customer_type",
    y="revenue"
)

plt.title("Revenue by Customer Type")
plt.xlabel("Customer Type")
plt.ylabel("Revenue (KES)")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "customer_revenue.png",
    dpi=300
)

plt.show()

# ==========================================
# 7. MONTHLY SALES ANALYSIS
# ==========================================

monthly_sales = (
    df.set_index("sale_date")
    .resample("MS")["revenue"]
    .sum()
    .reset_index()
)

print("\n========== MONTHLY REVENUE ==========")
print(monthly_sales.round(2).to_string(index=False))

plt.figure(figsize=(13, 6))

sns.lineplot(
    data=monthly_sales,
    x="sale_date",
    y="revenue",
    marker="o"
)

plt.title("Monthly Sales Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (KES)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "monthly_revenue_trend.png",
    dpi=300
)

plt.show()

# ==========================================
# 8. PROFITABILITY ANALYSIS
# ==========================================

category_analysis = (
    df.groupby("category")
    .agg(
        revenue=("revenue", "sum"),
        profit=("profit", "sum")
    )
)

category_analysis["profit_margin"] = (
    category_analysis["profit"]
    / category_analysis["revenue"] * 100
)

print("\n========== CATEGORY PROFITABILITY ==========")
print(category_analysis.sort_values(
    "profit", ascending=False
).round(2))

# ==========================================
# 9. EXPORT ANALYSIS RESULTS
# ==========================================

product_analysis.to_csv(
    PROJECT_DIR / "outputs" / "product_analysis.csv"
)

branch_analysis.to_csv(
    PROJECT_DIR / "outputs" / "branch_analysis.csv"
)

customer_analysis.to_csv(
    PROJECT_DIR / "outputs" / "customer_analysis.csv"
)

monthly_sales.to_csv(
    PROJECT_DIR / "outputs" / "monthly_sales.csv",
    index=False
)

category_analysis.to_csv(
    PROJECT_DIR / "outputs" / "category_analysis.csv"
)

print("\n==========================================")
print("EXPLORATORY DATA ANALYSIS COMPLETED")
print("==========================================")

print("Charts saved in:", OUTPUT_DIR)
print("Analysis tables saved in:", PROJECT_DIR / "outputs")


