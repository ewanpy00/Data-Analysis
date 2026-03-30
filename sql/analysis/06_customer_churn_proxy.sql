WITH last_purchase AS (
  SELECT
    c.customer_id,
    c.full_name,
    c.country,
    MAX(o.order_date) AS last_purchase_date
  FROM customers c
  JOIN orders o
    ON o.customer_id = c.customer_id
  WHERE o.order_status = 'completed'
  GROUP BY
    c.customer_id,
    c.full_name,
    c.country
),
cutoff AS (
  SELECT
    date(MAX(order_date), '-60 day') AS churn_cutoff_date
  FROM orders
  WHERE order_status = 'completed'
)
SELECT
  lp.customer_id,
  lp.full_name,
  lp.country,
  lp.last_purchase_date,
  cutoff.churn_cutoff_date
FROM last_purchase lp
CROSS JOIN cutoff
WHERE lp.last_purchase_date < cutoff.churn_cutoff_date
ORDER BY lp.last_purchase_date;

