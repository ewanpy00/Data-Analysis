WITH category_revenue AS (
  SELECT
    c.country,
    oi.product_category,
    SUM(oi.quantity * oi.unit_price) AS revenue
  FROM customers c
  JOIN orders o
    ON o.customer_id = c.customer_id
  JOIN order_items oi
    ON oi.order_id = o.order_id
  WHERE o.order_status = 'completed'
  GROUP BY
    c.country,
    oi.product_category
)
SELECT
  cr.country,
  cr.product_category,
  ROUND(cr.revenue, 2) AS revenue
FROM category_revenue cr
WHERE cr.revenue = (
  SELECT MAX(cr2.revenue)
  FROM category_revenue cr2
  WHERE cr2.country = cr.country
)
ORDER BY cr.country, cr.product_category;

