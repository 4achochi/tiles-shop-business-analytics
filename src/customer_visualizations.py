
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# 1. Define project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = PROJECT_DIR / "outputs" / "customer_segment_summary.csv"

OUTPUT_DIR = PROJECT_DIR / "outputs" / "customer_analysis"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 2. Load customer segmentation results
df = pd.read_csv(INPUT_PATH)

# 3. Set chart style
sns.set_theme(style="whitegrid")

# 4. Customer distribution chart
plt.figure(figsize=(11, 6))

sns.barplot(
    data=df,
    x="segment",
    y="customers"
)

plt.title("Customer Distribution by Segment", fontsize=15)
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30, ha="right")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "customer_distribution.png",
    dpi=300
)

plt.close()

# 5. Revenue by customer segment
plt.figure(figsize=(11, 6))

sns.barplot(
    data=df.sort_values("total_revenue", ascending=False),
    x="segment",
    y="total_revenue"
)

plt.title("Revenue by Customer Segment", fontsize=15)
plt.xlabel("Customer Segment")
plt.ylabel("Revenue (KES)")
plt.xticks(rotation=30, ha="right")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "customer_revenue.png",
    dpi=300
)

plt.close()

print("Customer visualisations created successfully!")

print("\nFiles saved in:")
print(OUTPUT_DIR)

