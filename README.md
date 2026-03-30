# SQL Data Analysis Project (SQL, Data Analysis)

This repository contains a small end-to-end SQL analytics project built around a simple e-commerce dataset (customers, orders, and order items).

The project demonstrates:
- Complex SQL queries using `JOIN`s, aggregations, and subqueries.
- Customer behavior analysis (revenue per customer, repeat purchase patterns, churn proxy).
- Revenue pattern analysis (monthly revenue, country revenue share, category mix).

## Project Structure

- `sql/schema.sql` - Database schema (SQLite).
- `sql/analysis/*.sql` - Analytical SQL queries.
- `src/db_setup.py` - Creates the SQLite database and loads deterministic sample data.
- `src/run_analysis.py` - Runs all SQL queries and exports results to `outputs/`.

## How to Run

1. Create the SQLite database and load sample data:
   - `python src/run_analysis.py --create-db --db data/analytics.db`

2. Run the analysis (defaults to all queries in `sql/analysis/`):
   - `python src/run_analysis.py --db data/analytics.db`

Query outputs are written as CSV files into `outputs/` (one file per SQL query).

## Dataset (Sample Data)

The sample data is embedded in `src/db_setup.py` to keep the project self-contained. The tables are:

- `customers(customer_id, full_name, country, signup_date)`
- `orders(order_id, customer_id, order_date, order_status)`
- `order_items(item_id, order_id, product_name, product_category, quantity, unit_price)`

Revenue is computed as `quantity * unit_price` and only `order_status = 'completed'` orders are included in the analysis.

## Included Analyses

The `sql/analysis/` folder contains ready-to-run queries. Typical outputs include:

- Customer revenue summary (JOIN + GROUP BY)
- Customers above average revenue (subquery / CTE + filtering)
- Monthly revenue and growth (aggregation over time)
- Revenue by country share (subquery for total revenue)
- Category mix for completed orders (JOIN + aggregation)
- Churn proxy based on last purchase date (subquery over the overall max date)

## Notes

All SQL is written for SQLite (uses `strftime` for month bucketing).

