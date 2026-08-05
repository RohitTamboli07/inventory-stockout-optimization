-- Stockout query examples
SELECT
    p.category,
    COUNT(DISTINCT s.product_id) AS product_count,
    SUM(s.qty_sold) AS total_units_sold,
    SUM(CASE WHEN s.qty_sold = 0 THEN 1 ELSE 0 END) AS zero_sales_days,
    AVG(s.qty_sold) AS avg_daily_sales
FROM sales_transactions s
JOIN products p ON p.product_id = s.product_id
GROUP BY p.category
ORDER BY total_units_sold DESC;

-- Products at highest stockout risk
SELECT
    s.product_id,
    p.product_name,
    p.category,
    SUM(s.qty_sold) AS total_sold,
    MAX(m.closing_stock) AS latest_closing_stock
FROM sales_transactions s
JOIN products p ON p.product_id = s.product_id
LEFT JOIN inventory_movements m ON m.product_id = s.product_id
GROUP BY s.product_id, p.product_name, p.category
HAVING MAX(m.closing_stock) IS NOT NULL
ORDER BY latest_closing_stock ASC, total_sold DESC;
