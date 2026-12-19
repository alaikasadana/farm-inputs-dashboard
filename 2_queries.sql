-- name: kpis
SELECT COUNT(*) AS orders,
       SUM(CASE WHEN status='Delivered' THEN quantity*unit_price END) AS revenue,
       ROUND(100.0*SUM(status='Returned')/COUNT(*),1)  AS return_pct,
       ROUND(100.0*SUM(status='Cancelled')/COUNT(*),1) AS cancel_pct
FROM orders JOIN products USING (product_id);

-- name: revenue_by_category
SELECT category, SUM(quantity*unit_price) AS revenue
FROM orders JOIN products USING (product_id)
WHERE status='Delivered' GROUP BY category ORDER BY revenue DESC;

-- name: revenue_by_state
SELECT state, SUM(quantity*unit_price) AS revenue
FROM orders JOIN products USING (product_id)
WHERE status='Delivered' GROUP BY state ORDER BY revenue DESC;

-- name: monthly_detail
SELECT CAST(strftime('%m', order_date) AS INTEGER) AS month, category, state,
       COUNT(*) AS orders,
       SUM(CASE WHEN status='Delivered' THEN quantity*unit_price ELSE 0 END) AS revenue,
       SUM(status='Returned') AS returned, SUM(status='Cancelled') AS cancelled
FROM orders JOIN products USING (product_id)
GROUP BY month, category, state;

-- name: stock_cover
-- days of cover = stock / average daily units sold in the last 30 days (2 to 31 December)
SELECT p.product, p.category, p.stock_units, p.lead_time_days,
       ROUND(SUM(o.quantity)/30.0,2) AS daily_units,
       ROUND(p.stock_units/(SUM(o.quantity)/30.0),1) AS days_of_cover
FROM products p JOIN orders o USING (product_id)
WHERE o.order_date >= '2025-12-02' AND o.status <> 'Cancelled'
GROUP BY p.product_id
ORDER BY days_of_cover - p.lead_time_days;


-- name: top_products
SELECT product, category, SUM(quantity) AS units_sold,
       SUM(quantity*unit_price) AS revenue
FROM orders JOIN products USING (product_id)
WHERE status='Delivered'
GROUP BY product_id
ORDER BY revenue DESC
LIMIT 10;

