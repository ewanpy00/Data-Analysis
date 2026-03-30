import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Tuple


def _project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def get_connection(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def setup_database(db_path: str) -> None:
    db_file = Path(db_path)
    db_file.parent.mkdir(parents=True, exist_ok=True)

    schema_path = _project_root() / "sql" / "schema.sql"
    if not schema_path.exists():
        raise FileNotFoundError(f"Missing schema file: {schema_path}")

    conn = get_connection(db_file)
    try:
        conn.executescript(schema_path.read_text(encoding="utf-8"))

        customers: List[Tuple[int, str, str, str]] = [
            (1, "Ava Johnson", "US", "2025-01-05"),
            (2, "Noah Kim", "US", "2025-02-10"),
            (3, "Sofia Martinez", "CA", "2025-01-20"),
            (4, "Liam Chen", "UK", "2025-03-02"),
            (5, "Mia Patel", "IN", "2025-01-28"),
            (6, "Ethan Brown", "US", "2025-02-25"),
            (7, "Olivia Nguyen", "CA", "2025-03-15"),
            (8, "James Williams", "UK", "2025-01-12"),
        ]

        orders: List[Tuple[int, int, str, str]] = [
            (1, 1, "2025-03-01", "completed"),
            (2, 1, "2025-03-20", "completed"),
            (3, 2, "2025-03-05", "completed"),
            (4, 2, "2025-04-12", "completed"),
            (5, 3, "2025-03-18", "completed"),
            (6, 3, "2025-05-01", "completed"),
            (7, 4, "2025-03-25", "completed"),
            (8, 5, "2025-04-02", "completed"),
            (9, 6, "2025-03-10", "completed"),
            (10, 6, "2025-03-28", "completed"),
            (11, 6, "2025-04-15", "completed"),
            (12, 7, "2025-04-20", "completed"),
            (13, 7, "2025-05-22", "completed"),
            (14, 8, "2025-02-18", "completed"),
            (15, 8, "2025-04-30", "completed"),
            (16, 5, "2025-05-10", "completed"),
            (17, 1, "2025-06-02", "completed"),
            (18, 2, "2025-06-18", "completed"),
            (19, 3, "2025-06-25", "completed"),
            (20, 4, "2025-05-15", "cancelled"),
            (21, 8, "2025-05-30", "completed"),
            (22, 6, "2025-06-10", "completed"),
        ]

        # For each order_id, list (product_name, product_category, quantity, unit_price)
        items_by_order: Dict[int, List[Tuple[str, str, int, float]]] = {
            1: [
                ("Wireless Headphones", "Electronics", 1, 79.99),
                ("Everyday T-Shirt", "Apparel", 2, 14.5),
            ],
            2: [
                ("Smartwatch Band", "Electronics", 1, 19.99),
                ("Ceramic Mug Set", "Home", 3, 12.0),
            ],
            3: [
                ("Bluetooth Speaker", "Electronics", 1, 59.0),
                ("Running Socks", "Apparel", 3, 9.5),
            ],
            4: [
                ("Yoga Mat", "Sports", 1, 39.99),
                ("Protein Bar Pack", "Sports", 4, 4.75),
            ],
            5: [
                ("Skincare Serum", "Beauty", 2, 24.0),
                ("Cotton Hoodie", "Apparel", 1, 34.99),
            ],
            6: [
                ("Air Purifier Filter", "Home", 2, 18.5),
                ("Shower Gel (3-pack)", "Beauty", 1, 16.99),
            ],
            7: [
                ("Portable Charger", "Electronics", 1, 29.99),
                ("Travel Organizer", "Home", 2, 11.5),
            ],
            8: [
                ("Denim Jeans", "Apparel", 1, 44.0),
                ("Sports Water Bottle", "Sports", 2, 12.75),
            ],
            9: [
                ("Gaming Mouse", "Electronics", 1, 49.99),
                ("Desk Organizer", "Home", 1, 13.25),
            ],
            10: [
                ("Face Cream", "Beauty", 1, 22.0),
                ("Sports Compression Shorts", "Sports", 2, 17.5),
            ],
            11: [
                ("4K HDMI Cable", "Electronics", 2, 8.99),
                ("Linen Bed Sheet", "Home", 1, 35.0),
            ],
            12: [
                ("Hair Conditioner", "Beauty", 2, 13.0),
                ("Cotton Towel", "Home", 3, 7.5),
            ],
            13: [
                ("Resistance Bands", "Sports", 1, 24.5),
                ("Sweatshirt", "Apparel", 1, 39.0),
            ],
            14: [
                ("Smart LED Bulb (4-pack)", "Home", 1, 27.0),
                ("Wireless Charger Stand", "Electronics", 1, 34.0),
            ],
            15: [
                ("Sports Cap", "Apparel", 2, 12.0),
                ("Premium Notebook", "Home", 2, 6.75),
            ],
            16: [
                ("Sunscreen SPF 50", "Beauty", 1, 19.5),
                ("Gym Gloves", "Sports", 1, 15.0),
            ],
            17: [
                ("Wireless Headphones", "Electronics", 1, 74.99),
                ("Ceramic Mug", "Home", 2, 13.5),
            ],
            18: [
                ("Bluetooth Speaker", "Electronics", 1, 64.0),
                ("Running Socks", "Apparel", 2, 10.0),
            ],
            19: [
                ("Skincare Serum", "Beauty", 1, 26.0),
                ("Air Purifier Filter", "Home", 1, 20.0),
            ],
            20: [
                ("Cancelled Item Placeholder", "Electronics", 1, 99.99),
                ("Cancelled Item Placeholder 2", "Home", 1, 49.99),
            ],
            21: [
                ("Smart LED Bulb (6-pack)", "Home", 1, 39.0),
                ("Travel Organizer", "Home", 1, 12.0),
            ],
            22: [
                ("4K HDMI Cable", "Electronics", 1, 9.99),
                ("Linen Bed Sheet (Queen)", "Home", 1, 42.0),
            ],
        }

        conn.executemany(
            "INSERT INTO customers(customer_id, full_name, country, signup_date) VALUES(?, ?, ?, ?);",
            customers,
        )
        conn.executemany(
            "INSERT INTO orders(order_id, customer_id, order_date, order_status) VALUES(?, ?, ?, ?);",
            orders,
        )

        item_rows: List[Tuple[Any, ...]] = []
        next_item_id = 1
        for order_id, order_items in sorted(items_by_order.items()):
            for product_name, product_category, quantity, unit_price in order_items:
                item_rows.append(
                    (
                        next_item_id,
                        order_id,
                        product_name,
                        product_category,
                        quantity,
                        round(unit_price, 2),
                    )
                )
                next_item_id += 1

        conn.executemany(
            """
            INSERT INTO order_items(item_id, order_id, product_name, product_category, quantity, unit_price)
            VALUES(?, ?, ?, ?, ?, ?);
            """.strip(),
            item_rows,
        )

        conn.commit()
    finally:
        conn.close()


if __name__ == "__main__":
    setup_database("data/analytics.db")

