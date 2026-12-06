
-- 1. Overall business performance

SELECT
    COUNT(DISTINCT transaction_id) AS transactions,
    SUM(quantity) AS units_sold,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS profit_margin
FROM sales;


-- 2. Top 10 products

SELECT
    p.product_name,
    SUM(s.quantity) AS units_sold,
    ROUND(SUM(s.revenue), 2) AS revenue,
    ROUND(SUM(s.profit), 2) AS profit
FROM sales s
JOIN products p ON s.product_id = p.product_id
GROUP BY p.product_id, p.product_name
ORDER BY revenue DESC
LIMIT 10;


-- 3. Branch performance

SELECT
    b.branch_name,
    COUNT(DISTINCT s.transaction_id) AS transactions,
    ROUND(SUM(s.revenue), 2) AS revenue,
    ROUND(SUM(s.profit), 2) AS profit
FROM sales s
JOIN branches b ON s.branch_id = b.branch_id
GROUP BY b.branch_id, b.branch_name
ORDER BY revenue DESC;


-- 4. Customer analysis

SELECT
    c.customer_type,
    COUNT(DISTINCT s.customer_id) AS customers,
    COUNT(*) AS transactions,
    ROUND(SUM(s.revenue), 2) AS revenue,
    ROUND(SUM(s.profit), 2) AS profit
FROM sales s
JOIN customers c ON s.customer_id = c.customer_id
GROUP BY c.customer_type
ORDER BY revenue DESC;


-- 5. Monthly sales

SELECT
    strftime('%Y-%m', sale_date) AS month,
    ROUND(SUM(revenue), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit
FROM sales
GROUP BY month
ORDER BY month;


-- 6. Payment methods

SELECT
    payment_method,
    COUNT(*) AS transactions,
    ROUND(SUM(revenue), 2) AS revenue
FROM sales
GROUP BY payment_method
ORDER BY revenue DESC;


-- 7. Top 10 customers

SELECT
    c.customer_name,
    c.customer_type,
    c.town,
    COUNT(*) AS transactions,
    ROUND(SUM(s.revenue), 2) AS total_spending
FROM sales s
JOIN customers c ON s.customer_id = c.customer_id
GROUP BY c.customer_id, c.customer_name,
         c.customer_type, c.town
ORDER BY total_spending DESC
LIMIT 10;


-- 8. Category profitability

SELECT
    p.category,
    SUM(s.quantity) AS units_sold,
    ROUND(SUM(s.revenue), 2) AS revenue,
    ROUND(SUM(s.profit), 2) AS profit,
    ROUND(SUM(s.profit) * 100.0 / SUM(s.revenue), 2)
        AS profit_margin
FROM sales s
JOIN products p ON s.product_id = p.product_id
GROUP BY p.category
ORDER BY profit DESC;
