WITH customer_revenue AS (
  SELECT
    c.customer_id,
    c.full_name,
    c.country,
    ROUND(SUM(oi.quantity * oi.unit_price), 2) AS total_revenue,
    COUNT(DISTINCT o.order_id) AS completed_orders
  FROM customers c
  JOIN orders o
    ON o.customer_id = c.customer_id
  JOIN order_items oi
    ON oi.order_id = o.order_id
  WHERE o.order_status = 'completed'
  GROUP BY
    c.customer_id,
    c.full_name,
    c.country
)
SELECT
  customer_id,
  full_name,
  country,
  completed_orders,
  total_revenue
FROM customer_revenue
WHERE total_revenue > (SELECT AVG(total_revenue) FROM customer_revenue)
ORDER BY total_revenue DESC;

