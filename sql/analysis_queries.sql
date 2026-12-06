-- Import data/tile_sales.csv into SQLite as a table named tile_sales.
-- All data is simulated for portfolio practice.

-- 1. Revenue and gross profit by branch
SELECT branch,
 ROUND(SUM(quantity_boxes * unit_selling_price_kes * (1-discount_pct)),0) AS net_revenue_kes,
 ROUND(SUM(quantity_boxes * unit_cost_kes),0) AS cost_of_goods_kes,
 ROUND(SUM(quantity_boxes * unit_selling_price_kes * (1-discount_pct))
       - SUM(quantity_boxes * unit_cost_kes),0) AS gross_profit_kes
FROM tile_sales GROUP BY branch ORDER BY net_revenue_kes DESC;

-- 2. Best-selling tile types
SELECT tile_type, SUM(quantity_boxes) AS boxes_sold,
 ROUND(SUM(quantity_boxes * unit_selling_price_kes * (1-discount_pct)),0) AS net_revenue_kes
FROM tile_sales GROUP BY tile_type ORDER BY net_revenue_kes DESC;

-- 3. Monthly revenue
SELECT strftime('%Y-%m', sale_date) AS sale_month,
 ROUND(SUM(quantity_boxes * unit_selling_price_kes * (1-discount_pct)),0) AS net_revenue_kes
FROM tile_sales GROUP BY sale_month ORDER BY sale_month;

-- 4. Customer segment performance
SELECT customer_type, COUNT(*) AS transactions, SUM(quantity_boxes) AS boxes_sold
FROM tile_sales GROUP BY customer_type ORDER BY boxes_sold DESC;

-- 5. Payment method distribution
SELECT payment_method, COUNT(*) AS transactions
FROM tile_sales GROUP BY payment_method ORDER BY transactions DESC;
