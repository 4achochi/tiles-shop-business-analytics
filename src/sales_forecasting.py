
import sqlite3
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.metrics import mean_absolute_error, mean_squared_error

# 1. Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = PROJECT_DIR / "data" / "tile_shop.db"

OUTPUT_DIR = PROJECT_DIR / "outputs" / "forecasting"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 2. Load daily sales from SQLite
connection = sqlite3.connect(DATABASE_PATH)

query = """
SELECT
    sale_date,
    SUM(revenue) AS daily_revenue
FROM sales
GROUP BY sale_date
ORDER BY sale_date
"""

df = pd.read_sql_query(query, connection)
connection.close()

# 3. Prepare dates and daily time series
df["sale_date"] = pd.to_datetime(df["sale_date"])
df = df.set_index("sale_date").asfreq("D")

# Fill days without transactions with zero sales
df["daily_revenue"] = df["daily_revenue"].fillna(0)

# 4. Create lag and calendar features
# 4. Create lag, rolling average and calendar features

# Calendar features
df["day_of_week"] = df.index.dayofweek
df["month"] = df.index.month
df["day_of_month"] = df.index.day
df["is_weekend"] = (df.index.dayofweek >= 5).astype(int)

# Historical sales features
df["lag_1"] = df["daily_revenue"].shift(1)
df["lag_7"] = df["daily_revenue"].shift(7)
df["lag_14"] = df["daily_revenue"].shift(14)
df["lag_28"] = df["daily_revenue"].shift(28)

# Rolling averages
df["rolling_mean_7"] = df["daily_revenue"].shift(1).rolling(7).mean()
df["rolling_mean_14"] = df["daily_revenue"].shift(1).rolling(14).mean()
df["rolling_mean_28"] = df["daily_revenue"].shift(1).rolling(28).mean()
df = df.dropna()

# 5. Chronological train-test split
split_index = int(len(df) * 0.8)

train = df.iloc[:split_index].copy()
test = df.iloc[split_index:].copy()

features = [
    "day_of_week",
    "month",
    "day_of_month",
    "is_weekend",
    "lag_1",
    "lag_7",
    "lag_14",
    "lag_28",
    "rolling_mean_7",
    "rolling_mean_14",
    "rolling_mean_28"
]
X_train = train[features]
y_train = train["daily_revenue"]

X_test = test[features]
y_test = test["daily_revenue"]

# 6. Baseline: previous week's sales
baseline_predictions = test["lag_7"]

baseline_mae = mean_absolute_error(
    y_test, baseline_predictions
)

baseline_rmse = np.sqrt(
    mean_squared_error(y_test, baseline_predictions)
)

# 7. Train Random Forest model
from sklearn.ensemble import RandomForestRegressor

model = RandomForestRegressor(
    n_estimators=200,
    max_depth=10,
    min_samples_leaf=3,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

# 8. Evaluate the model
model_mae = mean_absolute_error(y_test, predictions)

model_rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

# Avoid division by zero in MAPE
nonzero_mask = y_test != 0

model_mape = (
    np.mean(
        np.abs(
            (y_test[nonzero_mask] - predictions[nonzero_mask])
            / y_test[nonzero_mask]
        )
    ) * 100
)

baseline_mape = (
    np.mean(
        np.abs(
            (y_test[nonzero_mask] - baseline_predictions[nonzero_mask])
            / y_test[nonzero_mask]
        )
    ) * 100
)

# 9. Save evaluation results
results = pd.DataFrame({
    "Model": ["Weekly Baseline", "Random Forest"],
    "MAE": [baseline_mae, model_mae],
    "RMSE": [baseline_rmse, model_rmse],
    "MAPE": [baseline_mape, model_mape]
})

# 8.5 Generate a 30-day future forecast

history = df["daily_revenue"].copy()

# 12. Generate 30-day future sales forecast

future_predictions = []
future_dates = []

history = df["daily_revenue"].copy()

for i in range(30):

    next_date = history.index[-1] + pd.Timedelta(days=1)

    future_features = pd.DataFrame([{
        "day_of_week": next_date.dayofweek,
        "month": next_date.month,
        "day_of_month": next_date.day,
        "is_weekend": int(next_date.dayofweek >= 5),

        "lag_1": history.iloc[-1],
        "lag_7": history.iloc[-7],
        "lag_14": history.iloc[-14],
        "lag_28": history.iloc[-28],

        "rolling_mean_7": history.iloc[-7:].mean(),
        "rolling_mean_14": history.iloc[-14:].mean(),
        "rolling_mean_28": history.iloc[-28:].mean()
    }])

    predicted_revenue = model.predict(future_features)[0]

    future_dates.append(next_date)
    future_predictions.append(predicted_revenue)

    history.loc[next_date] = predicted_revenue


future_forecast = pd.DataFrame({
    "date": future_dates,
    "predicted_revenue": future_predictions
})

future_forecast.to_csv(
    OUTPUT_DIR / "30_day_sales_forecast.csv",
    index=False
)

print("\n========== 30-DAY FUTURE FORECAST ==========")
print(future_forecast.to_string(index=False))

print(
    f"\nExpected 30-day revenue: "
    f"KSh {future_forecast['predicted_revenue'].sum():,.2f}"
)

plt.figure(figsize=(14, 6))

plt.plot(
    future_forecast["date"],
    future_forecast["predicted_revenue"],
    marker="o",
    label="Predicted Revenue"
)

plt.title("30-Day Future Sales Forecast")
plt.xlabel("Date")
plt.ylabel("Predicted Revenue (KES)")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "30_day_sales_forecast.png",
    dpi=300
)

plt.close()


print(
    "\nExpected 30-day revenue: "
    f"KSh {future_forecast['predicted_revenue'].sum():,.2f}"
)

results.to_csv(
    OUTPUT_DIR / "model_evaluation.csv",
    index=False
)

# 10. Save actual vs predicted results
forecast_results = pd.DataFrame({
    "date": test.index,
    "actual_revenue": y_test.values,
    "baseline_prediction": baseline_predictions.values,
    "random_forest_prediction": predictions
})

forecast_results.to_csv(
    OUTPUT_DIR / "actual_vs_predicted.csv",
    index=False
)

# 11. Plot actual vs predicted revenue
plt.figure(figsize=(14, 6))

plt.plot(
    test.index,
    y_test.values,
    label="Actual Revenue"
)

plt.plot(
    test.index,
    predictions,
    label="Random Forest Prediction"
)

plt.title("Actual vs Predicted Daily Sales Revenue")
plt.xlabel("Date")
plt.ylabel("Revenue (KES)")
plt.legend()
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "actual_vs_predicted.png",
    dpi=300
)

plt.close()

# 12. Display results
print("\n========== SALES FORECASTING RESULTS ==========")

print(results.to_string(index=False))

print("\nTraining observations:", len(train))
print("Testing observations:", len(test))

print("\nBest model based on MAE:")

if model_mae < baseline_mae:
    print("Random Forest")
else:
    print("Weekly Baseline")

print("\nForecasting analysis completed successfully!")


# 13. Analyse prediction errors

forecast_results["error"] = (
    forecast_results["actual_revenue"]
    - forecast_results["random_forest_prediction"]
)

forecast_results["absolute_error"] = (
    forecast_results["error"].abs()
)

forecast_results["percentage_error"] = np.where(
    forecast_results["actual_revenue"] != 0,
    forecast_results["absolute_error"]
    / forecast_results["actual_revenue"] * 100,
    np.nan
)

# Save detailed error analysis
forecast_results.to_csv(
    OUTPUT_DIR / "forecast_error_analysis.csv",
    index=False
)

print("\n========== PREDICTION ERROR ANALYSIS ==========")

print(
    forecast_results[
        ["actual_revenue", "random_forest_prediction",
         "absolute_error", "percentage_error"]
    ].describe().round(2)
)

print("\nError analysis saved successfully!")


# 14. Identify the 10 worst predictions

worst_predictions = forecast_results.sort_values(
    "absolute_error",
    ascending=False
).head(10)

print("\n========== 10 WORST PREDICTIONS ==========")

print(
    worst_predictions[
        [
            "date",
            "actual_revenue",
            "random_forest_prediction",
            "absolute_error",
            "percentage_error"
        ]
    ].to_string(index=False)
)

worst_predictions.to_csv(
    OUTPUT_DIR / "worst_predictions.csv",
    index=False
)

# 15. Additional forecasting performance metrics

total_actual = forecast_results["actual_revenue"].sum()

total_absolute_error = forecast_results["absolute_error"].sum()

wape = (total_absolute_error / total_actual) * 100

forecast_bias = (
    forecast_results["random_forest_prediction"]
    - forecast_results["actual_revenue"]
).mean()

print("\n========== ADDITIONAL FORECAST METRICS ==========")

print(f"WAPE: {wape:.2f}%")

print(f"Forecast Bias: KSh {forecast_bias:,.2f}")

if forecast_bias < 0:
    print("Interpretation: The model generally UNDERestimates revenue.")
else:
    print("Interpretation: The model generally OVERestimates revenue.")
