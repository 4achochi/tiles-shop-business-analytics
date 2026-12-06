
# Tile Shop Sales Analytics Project

## 1. Project Overview

This project analyses the sales performance of a simulated Kenyan tile retail business using Python, SQL, machine learning and Streamlit.

The objective is to transform raw retail sales data into useful business insights that support decision-making, profitability analysis, customer relationship management and sales forecasting.

## 2. Business Objectives

- Evaluate overall business performance.
- Identify the best-performing products and branches.
- Analyse customer purchasing behaviour.
- Segment customers using RFM analysis.
- Evaluate payment methods.
- Forecast future sales revenue.
- Develop an interactive business intelligence dashboard.

## 3. Dataset Description

The project uses simulated retail data consisting of:

| Dataset | Records |
|---|---:|
| Sales transactions | 5,000 |
| Products | 20 |
| Customers | 500 |
| Branches | 3 |

The data represents a fictional Kenyan tile retailer. Financial values are expressed in Kenyan Shillings (KES).

**Important:** The dataset is synthetic and does not represent actual transactions from a real business.

## 4. Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- SQLite and SQL
- Scikit-learn
- Streamlit
- Git and GitHub

## 5. Business Performance Findings

The SQL analysis produced the following results:

| Performance Indicator | Result |
|---|---:|
| Total Revenue | KSh 105,800,929.60 |
| Total Profit | KSh 30,204,029.60 |
| Profit Margin | 28.55% |
| Transactions | 5,000 |
| Units Sold | 77,210 |
| Average Transaction Value | Approximately KSh 21,160 |

### Branch Performance

| Branch | Revenue | Profit |
|---|---:|---:|
| Nairobi CBD | KSh 58,982,994.10 | KSh 16,862,514.10 |
| Thika Branch | KSh 26,040,545.00 | KSh 7,456,445.00 |
| Nakuru Branch | KSh 20,777,390.50 | KSh 5,885,070.50 |

Nairobi CBD generated the highest revenue and profit among the three branches.

## 6. Customer Segmentation

RFM analysis was used to classify 500 customers into six segments.

| Customer Segment | Customers |
|---|---:|
| Champions | 78 |
| At Risk | 91 |
| Potential Loyalists | 102 |
| Loyal Customers | 68 |
| Lost / Inactive | 109 |
| New Customers | 52 |

The analysis highlights opportunities for customer retention, reactivation and loyalty programmes.

The segment classifications use heuristic, quintile-based RFM scoring.

## 7. Sales Forecasting

A Random Forest regression model was developed and compared against a weekly baseline model.

### Model Evaluation

| Model | MAE | RMSE | MAPE |
|---|---:|---:|---:|
| Weekly Baseline | 84,372.95 | 105,967.94 | 146.79% |
| Random Forest | 62,028.66 | 76,926.98 | 124.07% |

The Random Forest model achieved lower MAE and RMSE than the baseline.

However, its WAPE was approximately 42.80%, indicating substantial prediction errors. The model should therefore be treated as an experimental forecasting tool rather than a highly reliable sales prediction system.

### 30-Day Forecast

The model generated a 30-day forecast for 1–30 January 2027.

- Expected total revenue: KSh 4,232,745.08
- Average predicted daily revenue: KSh 141,091.50

These are model-generated estimates, not actual future sales.

## 8. Interactive Dashboard

The Streamlit dashboard provides:

- Business performance KPIs.
- Date-based filtering.
- Monthly revenue trends.
- Branch performance comparisons.
- Product and category analysis.
- Customer segmentation.
- Payment method analysis.
- Sales forecasting.
- Downloadable business reports.

## 9. Key Business Recommendations

1. Investigate the factors driving Nairobi CBD's strong performance and assess whether successful practices can be applied to other branches.
2. Develop targeted retention campaigns for At Risk customers.
3. Introduce loyalty initiatives to encourage repeat purchases.
4. Monitor product profitability alongside revenue to support inventory decisions.
5. Improve forecasting through additional historical data and further model experimentation.

## 10. Limitations

- The dataset is simulated and may not capture actual retail market behaviour.
- Customer segmentation is based on heuristic RFM scoring.
- The forecasting model has substantial prediction errors.
- The results should not be interpreted as evidence of real-world business performance.

## 11. Conclusion

This project demonstrates the application of data science and business analytics to a simulated retail business.

It combines data cleaning, exploratory analysis, SQL querying, customer segmentation, predictive modelling and interactive dashboard development into an end-to-end analytics workflow.

The project demonstrates practical skills in Python, SQL, machine learning, business intelligence and data storytelling.
