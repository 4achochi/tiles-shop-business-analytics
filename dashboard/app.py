import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path

# 1. Page configuration
st.set_page_config(
    page_title="Tile Shop Business Analytics",
    page_icon="🏬",
    layout="wide"
)

# 2. Dashboard title
st.title("🏬 Tile Shop Business Analytics Dashboard")
st.divider()

st.markdown(
    """
    ### Business Performance Overview

    An interactive analytics platform for monitoring sales,
    profitability, branch performance and customer behaviour.

    **Dataset Notice:** This project uses simulated retail sales
    data created for educational and portfolio demonstration purposes.
    It does not represent actual transactions from a real tile business.
    """
)

# 3. Project information
st.sidebar.title("Navigation")



st.sidebar.info(
    "Tile Shop Analytics Project\n\n"
    "Data Science | Business Intelligence | Sales Forecasting"
)


# 4. Database connection

# Locate the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Locate the SQLite database
DB_PATH = BASE_DIR / "data" / "tile_shop.db"

# Connect to the database
@st.cache_resource
def get_connection():
    return sqlite3.connect(
        DB_PATH,
        check_same_thread=False
    )

conn = get_connection()

# Load business data
sales = pd.read_sql_query(
    "SELECT * FROM sales",
    conn
)

sales["sale_date"] = pd.to_datetime(sales["sale_date"])


products = pd.read_sql_query(
    "SELECT * FROM products",
    conn
)

customers = pd.read_sql_query(
    "SELECT * FROM customers",
    conn
)

branches = pd.read_sql_query(
    "SELECT * FROM branches",
    conn
)

st.sidebar.subheader("Filter Sales by Date")

min_date = sales["sale_date"].min().date()
max_date = sales["sale_date"].max().date()

start_date = st.sidebar.date_input(
    "Start Date",
    min_date,
    min_value=min_date,
    max_value=max_date
)

end_date = st.sidebar.date_input(
    "End Date",
    max_date,
    min_value=min_date,
    max_value=max_date
)

# Filter sales using selected dates

filtered_sales = sales[
    (sales["sale_date"].dt.date >= start_date) &
    (sales["sale_date"].dt.date <= end_date)
]

st.subheader(
    f"Business Performance: {start_date} to {end_date}"
)


# Load customer segmentation results

SEGMENTATION_PATH = (
    BASE_DIR / "outputs" / "customer_segmentation.csv"
)

customer_segments = pd.read_csv(SEGMENTATION_PATH)

# Display database connection status
st.sidebar.success("Database connected successfully!")

# 5. Calculate business KPIs
total_revenue = filtered_sales["revenue"].sum()
total_profit = filtered_sales["profit"].sum()
total_transactions = filtered_sales["transaction_id"].nunique()
total_units_sold = filtered_sales["quantity"].sum()

average_transaction = (
    total_revenue / total_transactions
    if total_transactions > 0 else 0
)

profit_margin = (
    (total_profit / total_revenue) * 100
    if total_revenue > 0 else 0
)


# 6. Display business KPIs


st.subheader("Key Business Performance Indicators")

col1, col2, col3, col4, col5, col6 = st.columns(6)

col1.metric(
    "Total Revenue",
    f"KSh {total_revenue:,.2f}"
)

col2.metric(
    "Total Profit",
    f"KSh {total_profit:,.2f}"
)

col3.metric(
    "Transactions",
    f"{total_transactions:,}"
)

col4.metric(
    "Units Sold",
    f"{total_units_sold:,}"
)

col5.metric(
    "Average Transaction",
    f"KSh {average_transaction:,.2f}"
)

st.metric(
    "Overall Profit Margin",
    f"{profit_margin:.2f}%"
)
st.info(
    f"During this period, the business generated "
    f"KSh {total_revenue:,.2f} in revenue and "
    f"KSh {total_profit:,.2f} in profit across "
    f"{total_transactions:,} transactions, selling "
    f"{total_units_sold:,} units."
)
st.subheader("Revenue vs Profit")

col1, col2 = st.columns(2)

with col1:
    st.progress(min(profit_margin / 100, 1.0))
    st.caption(f"Profit margin: {profit_margin:.2f}%")

with col2:
    st.metric(
        "Revenue retained as profit",
        f"KSh {total_profit:,.2f}"
    )


# 7. Prepare monthly revenue data

sales["sale_date"] = pd.to_datetime(sales["sale_date"])

sales["month"] = sales["sale_date"].dt.to_period("M").astype(str)

# Monthly revenue based on selected date range

filtered_sales["month"] = (
    filtered_sales["sale_date"].dt.to_period("M").astype(str)
)

monthly_revenue = (
    filtered_sales.groupby("month")["revenue"]
    .sum()
    .reset_index()
)

# 8. Display monthly revenue trend

st.subheader("Monthly Revenue Trend")

st.line_chart(
    monthly_revenue.set_index("month")["revenue"]
)

# 9. Prepare branch revenue data

branch_revenue = (
    filtered_sales.groupby("branch_id")["revenue"]
    .sum()
    .reset_index()
)

# 10. Add branch names

branch_revenue = branch_revenue.merge(
    branches[["branch_id", "branch_name"]],
    on="branch_id",
    how="left"
)

# 11. Display branch revenue chart

st.subheader("Revenue by Branch")

st.bar_chart(
    branch_revenue.set_index("branch_name")["revenue"]
)

st.subheader("Transactions by Branch")

branch_transactions = (
    filtered_sales.groupby("branch_id")["transaction_id"]
    .nunique()
    .reset_index(name="transactions")
)

branch_transactions = branch_transactions.merge(
    branches[["branch_id", "branch_name"]],
    on="branch_id",
    how="left"
)

branch_transactions = branch_transactions.sort_values(
    "transactions", ascending=False
)

st.bar_chart(
    branch_transactions.set_index("branch_name")["transactions"]
)

st.subheader("Branch Performance Summary")

branch_summary = (
    filtered_sales.groupby("branch_id")
    .agg(
        transactions=("transaction_id", "nunique"),
        units_sold=("quantity", "sum"),
        revenue=("revenue", "sum"),
        profit=("profit", "sum")
    )
    .reset_index()
)

branch_summary = branch_summary.merge(
    branches[["branch_id", "branch_name"]],
    on="branch_id",
    how="left"
)

branch_summary["profit_margin"] = (
    branch_summary["profit"] /
    branch_summary["revenue"] * 100
)

branch_summary = branch_summary[
    [
        "branch_name",
        "transactions",
        "units_sold",
        "revenue",
        "profit",
        "profit_margin"
    ]
]

branch_csv = branch_summary.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Branch Performance Report",
    data=branch_csv,
    file_name="branch_performance_report.csv",
    mime="text/csv"
)


st.dataframe(
    branch_summary.style.format({
        "revenue": "KSh {:,.2f}",
        "profit": "KSh {:,.2f}",
        "profit_margin": "{:.2f}%"
    }),
    use_container_width=True,
    hide_index=True
)

# 12. Prepare product revenue data

product_revenue = (
    filtered_sales.groupby("product_id")["revenue"]
    .sum()
    .reset_index()
)

product_revenue = product_revenue.merge(
    products[["product_id", "product_name"]],
    on="product_id",
    how="left"
)

product_revenue = product_revenue.sort_values(
    by="revenue",
    ascending=False
)
# Revenue by product category

st.subheader("Revenue by Product Category")

category_revenue = (
    filtered_sales.groupby("product_id")["revenue"]
    .sum()
    .reset_index()
)

category_revenue = category_revenue.merge(
    products[["product_id", "category"]],
    on="product_id",
    how="left"
)

category_revenue = (
    category_revenue.groupby("category")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

st.bar_chart(
    category_revenue.set_index("category")["revenue"]
)

st.subheader("Profit by Product Category")

category_profit = (
    filtered_sales.groupby("product_id")["profit"]
    .sum()
    .reset_index()
)

category_profit = category_profit.merge(
    products[["product_id", "category"]],
    on="product_id",
    how="left"
)

category_profit = (
    category_profit.groupby("category")["profit"]
    .sum()
    .reset_index()
    .sort_values("profit", ascending=False)
)

st.bar_chart(
    category_profit.set_index("category")["profit"]
)


# 13. Display top 10 products

st.subheader("Top 10 Products by Revenue")

top_products = product_revenue.head(10)

st.bar_chart(
    top_products.set_index("product_name")["revenue"]
)

st.subheader("Product Performance Summary")

product_summary = (
    filtered_sales.groupby("product_id")
    .agg(
        units_sold=("quantity", "sum"),
        transactions=("transaction_id", "nunique"),
        revenue=("revenue", "sum"),
        profit=("profit", "sum")
    )
    .reset_index()
)

product_summary = product_summary.merge(
    products[["product_id", "product_name", "category"]],
    on="product_id",
    how="left"
)

product_summary = product_summary.sort_values(
    "revenue", ascending=False
)

product_summary["profit_margin"] = (
    product_summary["profit"] /
    product_summary["revenue"] * 100
)

product_summary = product_summary[
    [
        "product_name",
        "category",
        "units_sold",
        "transactions",
        "revenue",
        "profit",
        "profit_margin"
    ]
]

product_csv = product_summary.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Product Performance Report",
    data=product_csv,
    file_name="product_performance_report.csv",
    mime="text/csv"
)

st.dataframe(
    product_summary.style.format({
        "revenue": "KSh {:,.2f}",
        "profit": "KSh {:,.2f}",
        "profit_margin": "{:.2f}%"
    }),
    use_container_width=True,
    hide_index=True
)


# 14. Customer segmentation analysis

st.subheader("Customer Segmentation")

segment_counts = (
    customer_segments["segment"]
    .value_counts()
    .reset_index()
)

segment_counts.columns = ["segment", "customers"]

st.bar_chart(
    segment_counts.set_index("segment")["customers"]
)

# 15. Customer revenue by segment

segment_revenue = (
    customer_segments.groupby("segment")["monetary"]
    .sum()
    .reset_index()
    .sort_values("monetary", ascending=False)
)

st.subheader("Top 10 Customers by Revenue")

top_customers = (
    filtered_sales.groupby("customer_id")["revenue"]
    .sum()
    .reset_index()
)

top_customers = top_customers.merge(
    customers[["customer_id", "customer_name"]],
    on="customer_id",
    how="left"
)

top_customers = (
    top_customers.sort_values(
        "revenue", ascending=False
    ).head(10)
)

st.bar_chart(
    top_customers.set_index("customer_name")["revenue"]
)

st.subheader("Top 10 Customers by Profit")

top_customers_profit = (
    filtered_sales.groupby("customer_id")["profit"]
    .sum()
    .reset_index()
)

top_customers_profit = top_customers_profit.merge(
    customers[["customer_id", "customer_name"]],
    on="customer_id",
    how="left"
)

top_customers_profit = (
    top_customers_profit.sort_values(
        "profit", ascending=False
    ).head(10)
)

st.bar_chart(
    top_customers_profit.set_index("customer_name")["profit"]
)

customer_summary = (
    filtered_sales.groupby("customer_id")
    .agg(
        transactions=("transaction_id", "nunique"),
        units_purchased=("quantity", "sum"),
        revenue=("revenue", "sum"),
        profit=("profit", "sum")
    )
    .reset_index()
)

customer_summary = customer_summary.merge(
    customers[["customer_id", "customer_name"]],
    on="customer_id",
    how="left"
)

customer_summary = customer_summary.sort_values(
    "revenue", ascending=False
)

customer_csv = customer_summary.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Customer Performance Report",
    data=customer_csv,
    file_name="customer_performance_report.csv",
    mime="text/csv"
)


# Load 30-day sales forecast

FORECAST_PATH = (
    BASE_DIR / "outputs" / "forecasting"
    / "30_day_sales_forecast.csv"
)

sales_forecast = pd.read_csv(FORECAST_PATH)

sales_forecast["date"] = pd.to_datetime(
    sales_forecast["date"]
)

# 16. Display customer revenue by segment

st.subheader("Revenue Contribution by Customer Segment")

st.bar_chart(
    segment_revenue.set_index("segment")["monetary"]
)

# 17. Revenue by payment method

payment_revenue = (
    filtered_sales.groupby("payment_method")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

# 18. Display payment method analysis

st.subheader("Revenue by Payment Method")

st.bar_chart(
    payment_revenue.set_index("payment_method")["revenue"]
)
st.subheader("Transactions by Payment Method")

payment_transactions = (
    filtered_sales.groupby("payment_method")["transaction_id"]
    .nunique()
    .reset_index(name="transactions")
    .sort_values("transactions", ascending=False)
)

st.bar_chart(
    payment_transactions.set_index("payment_method")["transactions"]
)
# 19. Display 30-day sales forecast

st.subheader("30-Day Sales Revenue Forecast")

st.line_chart(
    sales_forecast.set_index("date")["predicted_revenue"]
)

# 20. Calculate forecast KPIs

total_forecast = sales_forecast["predicted_revenue"].sum()

average_forecast = sales_forecast["predicted_revenue"].mean()

highest_forecast = sales_forecast["predicted_revenue"].max()

lowest_forecast = sales_forecast["predicted_revenue"].min()

# 21. Display forecast KPIs

st.subheader("Forecast Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Expected 30-Day Revenue",
    f"KSh {total_forecast:,.2f}"
)

col2.metric(
    "Average Daily Revenue",
    f"KSh {average_forecast:,.2f}"
)

col3.metric(
    "Highest Daily Forecast",
    f"KSh {highest_forecast:,.2f}"
)

col4.metric(
    "Lowest Daily Forecast",
    f"KSh {lowest_forecast:,.2f}"
)

# 22. Display detailed forecast table

st.subheader("Daily Sales Forecast Details")

st.dataframe(
    sales_forecast,
    use_container_width=True
)

# 23. Download forecast data

forecast_csv = sales_forecast.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download 30-Day Forecast (CSV)",
    data=forecast_csv,
    file_name="tile_shop_30_day_forecast.csv",
    mime="text/csv"
)

# 24. Executive business insights

st.subheader("Key Business Insights")

top_branch = branch_revenue.iloc[0]
top_product = product_revenue.iloc[0]
top_segment = segment_revenue.iloc[0]

st.write(
    f"**Top Performing Branch:** "
    f"{top_branch['branch_name']} — "
    f"KSh {top_branch['revenue']:,.2f} revenue"
)

st.write(
    f"**Top Revenue Product:** "
    f"{top_product['product_name']} — "
    f"KSh {top_product['revenue']:,.2f} revenue"
)

st.write(
    f"**Leading Customer Segment:** "
    f"{top_segment['segment']} — "
    f"KSh {top_segment['monetary']:,.2f} revenue"
)

# 25. Calculate profit by branch

branch_profit = (
    filtered_sales.groupby("branch_id")["profit"]
    .sum()
    .reset_index()
)

branch_profit = branch_profit.merge(
    branches[["branch_id", "branch_name"]],
    on="branch_id",
    how="left"
)

branch_profit = branch_profit.sort_values(
    by="profit",
    ascending=False
)

# 26. Display branch profitability

st.subheader("Profit by Branch")

st.bar_chart(
    branch_profit.set_index("branch_name")["profit"]
)

# 27. Calculate profit margin by branch

branch_profit_margin = (
    filtered_sales.groupby("branch_id")
    .agg(
        total_revenue=("revenue", "sum"),
        total_profit=("profit", "sum")
    )
    .reset_index()
)

branch_profit_margin["profit_margin"] = (
    branch_profit_margin["total_profit"]
    / branch_profit_margin["total_revenue"]
) * 100

branch_profit_margin = branch_profit_margin.merge(
    branches[["branch_id", "branch_name"]],
    on="branch_id",
    how="left"
)

# 28. Display branch profit margins

st.subheader("Profit Margin by Branch")

st.bar_chart(
    branch_profit_margin.set_index("branch_name")["profit_margin"]
)

# 29. Calculate profit by product

product_profit = (
    filtered_sales.groupby("product_id")["profit"]
    .sum()
    .reset_index()
)

product_profit = product_profit.merge(
    products[["product_id", "product_name"]],
    on="product_id",
    how="left"
)

product_profit = product_profit.sort_values(
    by="profit",
    ascending=False
)

# 30. Display product profitability

st.subheader("Top 10 Products by Profit")

top_profit_products = product_profit.head(10)

st.bar_chart(
    top_profit_products.set_index("product_name")["profit"]
)

# 4. Dashboard introduction
st.subheader("Welcome to the Business Analytics Dashboard")

st.write(
    """
    This dashboard provides insights into the performance of a
    simulated Kenyan tile retail business.

    Use this platform to explore sales trends, product performance,
    branch profitability and customer segmentation.
    """
)

st.success("Dashboard application initialized successfully!")

st.divider()

st.markdown(
    """
    <div style="text-align: center; color: grey;">
        <p><b>Tile Shop Business Analytics Dashboard</b></p>
        <p>Developed using Python, SQL, Pandas, Scikit-learn and Streamlit</p>
        <p>Data Science | Business Intelligence | Predictive Analytics</p>
        <p>© 2026 | Portfolio Project by Gregory Achochi</p>
    </div>
    """,
    unsafe_allow_html=True
)
