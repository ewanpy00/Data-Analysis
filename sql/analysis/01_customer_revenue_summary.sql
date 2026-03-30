SELECT
  c.customer_id,
  c.full_name,
  c.country,
  c.signup_date,
  COUNT(DISTINCT o.order_id) AS completed_orders,
  ROUND(SUM(oi.quantity * oi.unit_price), 2) AS total_revenue,
  ROUND(
    SUM(oi.quantity * oi.unit_price) * 1.0 / NULLIF(COUNT(DISTINCT o.order_id), 0),
    2
  ) AS avg_order_value
FROM customers c
JOIN orders o
  ON o.customer_id = c.customer_id
JOIN order_items oi
  ON oi.order_id = o.order_id
WHERE o.order_status = 'completed'
GROUP BY
  c.customer_id,
  c.full_name,
  c.country,
  c.signup_date
ORDER BY total_revenue DESC;

