PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
  customer_id   INTEGER PRIMARY KEY,
  full_name     TEXT NOT NULL,
  country       TEXT NOT NULL,
  signup_date   DATE NOT NULL
);

CREATE TABLE orders (
  order_id      INTEGER PRIMARY KEY,
  customer_id   INTEGER NOT NULL,
  order_date    DATE NOT NULL,
  order_status  TEXT NOT NULL,
  FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

CREATE TABLE order_items (
  item_id          INTEGER PRIMARY KEY,
  order_id         INTEGER NOT NULL,
  product_name    TEXT NOT NULL,
  product_category TEXT NOT NULL,
  quantity        INTEGER NOT NULL,
  unit_price       NUMERIC(10, 2) NOT NULL,
  FOREIGN KEY (order_id) REFERENCES orders(order_id)
);

CREATE INDEX idx_orders_order_date ON orders(order_date);
CREATE INDEX idx_orders_customer_id ON orders(customer_id);

