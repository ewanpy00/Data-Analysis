WITH country_revenue AS (
  SELECT
    c.country,
    SUM(oi.quantity * oi.unit_price) AS revenue
  FROM customers c
  JOIN orders o
    ON o.customer_id = c.customer_id
  JOIN order_items oi
    ON oi.order_id = o.order_id
  WHERE o.order_status = 'completed'
  GROUP BY
    c.country
)
SELECT
  country,
  ROUND(revenue, 2) AS revenue,
  ROUND(
    revenue * 1.0 / (SELECT SUM(revenue) FROM country_revenue),
    4
  ) AS revenue_share
FROM country_revenue
ORDER BY revenue DESC;

