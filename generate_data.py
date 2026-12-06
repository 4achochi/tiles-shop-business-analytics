
import pandas as pd
import numpy as np
from pathlib import Path

# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

np.random.seed(42)


PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_DIR / "data" / "raw"

RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. CREATE PRODUCT DATA
# --------------------------------------------------

products = pd.DataFrame({
    "product_id": [f"P{i:03d}" for i in range(1, 21)],
    "product_name": [
        "Ceramic White Gloss",
        "Ceramic Grey Matte",
        "Porcelain Marble White",
        "Porcelain Black Gloss",
        "Granite Floor Tile",
        "Wood Effect Brown",
        "Bathroom Anti-Slip",
        "Kitchen Wall Tile",
        "Outdoor Stone Tile",
        "Ivory Ceramic",
        "Luxury Marble Beige",
        "Porcelain Silver Grey",
        "Decorative Mosaic",
        "Terracotta Rustic",
        "Polished Cream Tile",
        "Slate Effect Black",
        "Large Format White",
        "Blue Ceramic Tile",
        "Textured Sandstone",
        "Premium Marble Grey"
    ],
    "category": [
        "Ceramic", "Ceramic", "Porcelain", "Porcelain",
        "Granite", "Porcelain", "Ceramic", "Ceramic",
        "Outdoor", "Ceramic", "Porcelain", "Porcelain",
        "Decorative", "Ceramic", "Porcelain", "Outdoor",
        "Porcelain", "Ceramic", "Outdoor", "Porcelain"
    ],
    "size": [
        "40x40", "40x40", "60x60", "60x60",
        "60x60", "20x100", "30x30", "30x60",
        "50x50", "40x40", "60x120", "60x60",
        "30x30", "40x40", "60x60", "50x50",
        "80x80", "30x30", "50x50", "60x120"
    ],
    "unit_cost": [
        650, 700, 1200, 1350, 1500,
        1100, 500, 550, 900, 600,
        1600, 1300, 850, 580, 1250,
        950, 1800, 520, 1000, 1700
    ],
    "unit_price": [
        950, 1000, 1700, 1900, 2100,
        1550, 750, 800, 1300, 900,
        2300, 1850, 1250, 850, 1800,
        1400, 2500, 780, 1450, 2400
    ]
})

products.to_csv(
    RAW_DATA_DIR / "products.csv",
    index=False
)


# --------------------------------------------------
# 3. CREATE CUSTOMER DATA
# --------------------------------------------------

first_names = [
    "John", "Mary", "Peter", "Grace", "David",
    "Faith", "James", "Anne", "Brian", "Mercy",
    "Kevin", "Sarah", "Daniel", "Esther", "Joseph"
]

last_names = [
    "Mwangi", "Otieno", "Kamau", "Wanjiku",
    "Ochieng", "Kiptoo", "Njoroge", "Achieng",
    "Maina", "Mutua", "Wekesa", "Kimani"
]

towns = [
    "Nairobi", "Kiambu", "Thika", "Machakos",
    "Nakuru", "Eldoret", "Kisumu", "Mombasa",
    "Nyeri", "Meru"
]

customers = pd.DataFrame({
    "customer_id": [
        f"C{i:04d}" for i in range(1, 501)
    ],
    "customer_name": [
        f"{np.random.choice(first_names)} "
        f"{np.random.choice(last_names)}"
        for _ in range(500)
    ],
    "town": np.random.choice(towns, 500),
    "customer_type": np.random.choice(
        ["Individual", "Contractor", "Wholesaler"],
        500,
        p=[0.65, 0.25, 0.10]
    )
})

customers.to_csv(
    RAW_DATA_DIR / "customers.csv",
    index=False
)


# --------------------------------------------------
# 4. CREATE BRANCH DATA
# --------------------------------------------------

branches = pd.DataFrame({
    "branch_id": ["B001", "B002", "B003"],
    "branch_name": [
        "Nairobi CBD",
        "Thika Branch",
        "Nakuru Branch"
    ],
    "town": ["Nairobi", "Thika", "Nakuru"]
})

branches.to_csv(
    RAW_DATA_DIR / "branches.csv",
    index=False
)


# --------------------------------------------------
# 5. GENERATE 5,000 SALES TRANSACTIONS
# --------------------------------------------------

number_of_transactions = 5000

sales = pd.DataFrame({
    "transaction_id": [
        f"T{i:05d}"
        for i in range(1, number_of_transactions + 1)
    ],
    "sale_date": pd.to_datetime(
        np.random.choice(
            pd.date_range(
                start="2025-01-01",
                end="2026-12-31"
            ),
            number_of_transactions
        )
    ),
    "customer_id": np.random.choice(
        customers["customer_id"],
        number_of_transactions
    ),
    "product_id": np.random.choice(
        products["product_id"],
        number_of_transactions,
        p=[
            0.08, 0.07, 0.08, 0.05, 0.06,
            0.05, 0.06, 0.06, 0.04, 0.06,
            0.04, 0.05, 0.04, 0.05, 0.05,
            0.04, 0.03, 0.04, 0.03, 0.02
        ]
    ),
    "branch_id": np.random.choice(
        branches["branch_id"],
        number_of_transactions,
        p=[0.55, 0.25, 0.20]
    ),
    "quantity": np.random.randint(
        1, 31, number_of_transactions
    ),
    "discount_rate": np.random.choice(
        [0.00, 0.02, 0.05, 0.10],
        number_of_transactions,
        p=[0.50, 0.20, 0.20, 0.10]
    ),
    "payment_method": np.random.choice(
        ["M-Pesa", "Cash", "Card", "Bank Transfer"],
        number_of_transactions,
        p=[0.55, 0.20, 0.10, 0.15]
    )
})

# Attach product prices and costs
sales = sales.merge(
    products[["product_id", "unit_cost", "unit_price"]],
    on="product_id",
    how="left"
)

# Calculate financial metrics
sales["gross_sales"] = (
    sales["quantity"] * sales["unit_price"]
)

sales["discount_amount"] = (
    sales["gross_sales"] * sales["discount_rate"]
)

sales["revenue"] = (
    sales["gross_sales"] - sales["discount_amount"]
)

sales["total_cost"] = (
    sales["quantity"] * sales["unit_cost"]
)

sales["profit"] = (
    sales["revenue"] - sales["total_cost"]
)

sales["profit_margin"] = (
    sales["profit"] / sales["revenue"] * 100
).round(2)

# Format dates
sales["sale_date"] = sales["sale_date"].dt.strftime(
    "%Y-%m-%d"
)

# Save sales data
sales.to_csv(
    RAW_DATA_DIR / "sales.csv",
    index=False
)


# --------------------------------------------------
# 6. DISPLAY GENERATION SUMMARY
# --------------------------------------------------

print("\n====================================")
print("TILE SHOP DATA GENERATION COMPLETE")
print("====================================")

print(f"Sales transactions: {len(sales):,}")
print(f"Customers: {len(customers):,}")
print(f"Products: {len(products):,}")
print(f"Branches: {len(branches):,}")

print("\nTotal Revenue (KES):",
      round(sales["revenue"].sum(), 2))

print("Total Profit (KES):",
      round(sales["profit"].sum(), 2))

print("\nFiles saved successfully in:")
print(RAW_DATA_DIR)

print("\n====================================")





