SELECT
    c.name AS customer_name,
    c.city,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(oi.item_price * oi.quantity) AS total_revenue
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN payments p ON o.order_id = p.order_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products pr ON oi.product_id = pr.product_id
WHERE p.payment_status = 'Paid'
GROUP BY c.customer_id, c.name, c.city
ORDER BY total_revenue DESC;
-- Generate a single SQL query for SQLite that:
--
-- Joins customers, orders, order_items, products, and payments.
-- Calculates for each customer:
--   - Total number of orders
--   - Total revenue generated
-- Includes only records where payment_status = 'Paid'
-- Displays exactly these columns:
--   customer_name, city, total_orders, total_revenue
-- Sorts the result by highest total_revenue in descending order.
-- Output ONLY the SQL query.
-- Do NOT explain anything.

