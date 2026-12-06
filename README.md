
# 🏬 Tile Shop Sales Analytics

### End-to-End Data Science | Business Intelligence | Predictive Analytics

An end-to-end analytics project exploring the sales performance of a simulated Kenyan tile retail business using Python, SQL, Machine Learning and Streamlit.

The project transforms raw retail data into actionable business insights through data analysis, customer segmentation, sales forecasting and an interactive dashboard.

---

## 📊 Dashboard Preview

![Tile Shop Analytics Dashboard](screenshots/dashboard_overview.png)

---

## 🎯 Project Objectives

- Analyse overall sales and profitability.
- Identify top-performing products and branches.
- Understand customer purchasing behaviour.
- Perform RFM customer segmentation.
- Evaluate payment methods.
- Develop a sales forecasting model.
- Build an interactive business intelligence dashboard.

## 🛠️ Technologies Used

| Technology | Application |
|---|---|
| Python | Data analysis and processing |
| Pandas & NumPy | Data manipulation |
| Matplotlib & Seaborn | Data visualisation |
| SQLite & SQL | Database management and querying |
| Scikit-learn | Machine learning and forecasting |
| Streamlit | Interactive dashboard |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
tile_shop_analytics/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── tile_shop.db
│
├── src/
│   ├── generate_data.py
│   ├── data_quality.py
│   ├── eda.py
│   ├── create_database.py
│   ├── run_sql_analysis.py
│   ├── customer_segmentation.py
│   ├── customer_visualizations.py
│   └── sales_forecasting.py
│
├── sql/
│   ├── analysis_queries.sql
│   └── business_queries.sql
│
├── dashboard/
│   └── app.py
│
├── outputs/
│   ├── figures/
│   ├── sql_results/
│   ├── customer_analysis/
│   └── forecasting/
│
├── docs/
│   └── project_report.md
│
├── screenshots/
│   └── dashboard_overview.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 📈 Key Business Findings

The analysis covered 5,000 simulated sales transactions.

| Business Metric | Result |
|---|---:|
| Total Revenue | KSh 105.80 Million |
| Total Profit | KSh 30.20 Million |
| Profit Margin | 28.55% |
| Transactions | 5,000 |
| Units Sold | 77,210 |
| Average Transaction Value | KSh 21,160 |

### Branch Performance

Nairobi CBD was the leading branch:

| Branch | Revenue |
|---|---:|
| Nairobi CBD | KSh 58.98M |
| Thika Branch | KSh 26.04M |
| Nakuru Branch | KSh 20.78M |

### Customer Segmentation

RFM analysis classified 500 customers into six segments:

- Champions: 78
- Loyal Customers: 68
- Potential Loyalists: 102
- At Risk: 91
- Lost / Inactive: 109
- New Customers: 52

### Sales Forecasting

A Random Forest model was compared with a weekly baseline.

| Model | MAE | RMSE |
|---|---:|---:|
| Weekly Baseline | 84,372.95 | 105,967.94 |
| Random Forest | 62,028.66 | 76,926.98 |

The Random Forest performed better on MAE and RMSE, although forecasting errors remained substantial.

The model generated a 30-day forecast for January 2027 with an estimated total revenue of KSh 4.23 million.

These predictions are experimental estimates, not guaranteed future sales.

## 🚀 Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/4achochi/tile-shop-sales-analytics.git
```

### 2. Navigate into the project

```bash
cd tile-shop-sales-analytics
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Launch the dashboard

```bash
python -m streamlit run dashboard/app.py
```

Open the local URL displayed in your terminal.

**Note:** The project uses a simulated dataset. If the database and generated output files are not included in the repository, run the relevant scripts in `src/` to regenerate them before launching the dashboard.

## 💡 Business Recommendations

1. Investigate the success factors behind Nairobi CBD's strong sales performance.
2. Develop retention campaigns for At Risk customers.
3. Strengthen customer loyalty initiatives.
4. Monitor product profitability to support inventory decisions.
5. Improve forecasting through further model development and additional data.

## ⚠️ Dataset Disclaimer

This project uses synthetic retail data generated for educational and portfolio demonstration purposes. It does not represent actual transactions from a real Kenyan tile retailer.

## 👨‍💻 Author

**4achochi**

Data Science Undergraduate | Business Analytics | Banking Analytics | Machine Learning

GitHub: [github.com/4achochi](https://github.com/4achochi)

---

*Built as an end-to-end Data Science and Business Intelligence portfolio project.*

# 🏬 Tile Shop Sales Analytics

### End-to-End Data Science | Business Intelligence | Predictive Analytics

An end-to-end analytics project exploring the sales performance of a simulated Kenyan tile retail business using Python, SQL, Machine Learning and Streamlit.

The project transforms raw retail data into actionable business insights through data analysis, customer segmentation, sales forecasting and an interactive dashboard.

---

## 📊 Dashboard Preview

![Tile Shop Analytics Dashboard](screenshots/dashboard_overview.png)

---

## 🎯 Project Objectives

- Analyse overall sales and profitability.
- Identify top-performing products and branches.
- Understand customer purchasing behaviour.
- Perform RFM customer segmentation.
- Evaluate payment methods.
- Develop a sales forecasting model.
- Build an interactive business intelligence dashboard.

## 🛠️ Technologies Used

| Technology | Application |
|---|---|
| Python | Data analysis and processing |
| Pandas & NumPy | Data manipulation |
| Matplotlib & Seaborn | Data visualisation |
| SQLite & SQL | Database management and querying |
| Scikit-learn | Machine learning and forecasting |
| Streamlit | Interactive dashboard |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
tile_shop_analytics/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── tile_shop.db
│
├── src/
│   ├── generate_data.py
│   ├── data_quality.py
│   ├── eda.py
│   ├── create_database.py
│   ├── run_sql_analysis.py
│   ├── customer_segmentation.py
│   ├── customer_visualizations.py
│   └── sales_forecasting.py
│
├── sql/
│   ├── analysis_queries.sql
│   └── business_queries.sql
│
├── dashboard/
│   └── app.py
│
├── outputs/
│   ├── figures/
│   ├── sql_results/
│   ├── customer_analysis/
│   └── forecasting/
│
├── docs/
│   └── project_report.md
│
├── screenshots/
│   └── dashboard_overview.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 📈 Key Business Findings

The analysis covered 5,000 simulated sales transactions.

| Business Metric | Result |
|---|---:|
| Total Revenue | KSh 105.80 Million |
| Total Profit | KSh 30.20 Million |
| Profit Margin | 28.55% |
| Transactions | 5,000 |
| Units Sold | 77,210 |
| Average Transaction Value | KSh 21,160 |

### Branch Performance

Nairobi CBD was the leading branch:

| Branch | Revenue |
|---|---:|
| Nairobi CBD | KSh 58.98M |
| Thika Branch | KSh 26.04M |
| Nakuru Branch | KSh 20.78M |

### Customer Segmentation

RFM analysis classified 500 customers into six segments:

- Champions: 78
- Loyal Customers: 68
- Potential Loyalists: 102
- At Risk: 91
- Lost / Inactive: 109
- New Customers: 52

### Sales Forecasting

A Random Forest model was compared with a weekly baseline.

| Model | MAE | RMSE |
|---|---:|---:|
| Weekly Baseline | 84,372.95 | 105,967.94 |
| Random Forest | 62,028.66 | 76,926.98 |

The Random Forest performed better on MAE and RMSE, although forecasting errors remained substantial.

The model generated a 30-day forecast for January 2027 with an estimated total revenue of KSh 4.23 million.

These predictions are experimental estimates, not guaranteed future sales.

## 🚀 Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/4achochi/tile-shop-sales-analytics.git
```

### 2. Navigate into the project

```bash
cd tile-shop-sales-analytics
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Launch the dashboard

```bash
python -m streamlit run dashboard/app.py
```

Open the local URL displayed in your terminal.

**Note:** The project uses a simulated dataset. If the database and generated output files are not included in the repository, run the relevant scripts in `src/` to regenerate them before launching the dashboard.

## 💡 Business Recommendations

1. Investigate the success factors behind Nairobi CBD's strong sales performance.
2. Develop retention campaigns for At Risk customers.
3. Strengthen customer loyalty initiatives.
4. Monitor product profitability to support inventory decisions.
5. Improve forecasting through further model development and additional data.

## ⚠️ Dataset Disclaimer

This project uses synthetic retail data generated for educational and portfolio demonstration purposes. It does not represent actual transactions from a real Kenyan tile retailer.

## 👨‍💻 Author

**4achochi**

Data Science Undergraduate | Business Analytics | Banking Analytics | Machine Learning

GitHub: [github.com/4achochi](https://github.com/4achochi)

---

*Built as an end-to-end Data Science and Business Intelligence portfolio project.*
