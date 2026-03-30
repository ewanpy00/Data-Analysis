WITH monthly AS (
  SELECT
    strftime('%Y-%m', o.order_date) AS month,
    SUM(oi.quantity * oi.unit_price) AS revenue
  FROM orders o
  JOIN order_items oi
    ON oi.order_id = o.order_id
  WHERE o.order_status = 'completed'
  GROUP BY
    strftime('%Y-%m', o.order_date)
)
SELECT
  month,
  ROUND(revenue, 2) AS revenue,
  ROUND(
    (revenue - LAG(revenue) OVER (ORDER BY month)) * 1.0
    / NULLIF(LAG(revenue) OVER (ORDER BY month), 0),
    4
  ) AS mom_growth_rate
FROM monthly
ORDER BY month;

