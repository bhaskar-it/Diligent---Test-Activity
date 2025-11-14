import csv
import sqlite3
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
DB_PATH = DATA_DIR / "ecom.db"

TABLE_DDL = {
    "users": """
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            signup_date TEXT NOT NULL,
            segment TEXT NOT NULL
        )
    """,
    "products": """
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            unit_price REAL NOT NULL,
            inventory INTEGER NOT NULL
        )
    """,
    "orders": """
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL REFERENCES users(user_id),
            order_date TEXT NOT NULL,
            status TEXT NOT NULL,
            shipping_country TEXT NOT NULL
        )
    """,
    "order_items": """
        CREATE TABLE IF NOT EXISTS order_items (
            order_item_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL REFERENCES orders(order_id),
            product_id INTEGER NOT NULL REFERENCES products(product_id),
            quantity INTEGER NOT NULL,
            item_price REAL NOT NULL
        )
    """,
    "payments": """
        CREATE TABLE IF NOT EXISTS payments (
            payment_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL REFERENCES orders(order_id),
            payment_date TEXT NOT NULL,
            amount REAL NOT NULL,
            method TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """,
}


def reset_tables(conn):
    cursor = conn.cursor()
    for table in reversed(list(TABLE_DDL.keys())):
        cursor.execute(f"DROP TABLE IF EXISTS {table}")
    conn.commit()
    for ddl in TABLE_DDL.values():
        cursor.execute(ddl)
    conn.commit()


def load_csv(conn, table):
    csv_path = DATA_DIR / f"{table}.csv"
    if not csv_path.exists():
        raise FileNotFoundError(f"Missing {csv_path}. Run generate_data.py first.")

    with csv_path.open("r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = [tuple(row[col] for col in reader.fieldnames) for row in reader]

    placeholders = ",".join(["?"] * len(reader.fieldnames))
    columns = ",".join(reader.fieldnames)
    conn.executemany(
        f"INSERT INTO {table} ({columns}) VALUES ({placeholders})",
        rows,
    )
    conn.commit()
    print(f"Inserted {len(rows)} rows into {table}")


def main():
    DATA_DIR.mkdir(exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()
    conn = sqlite3.connect(DB_PATH)
    try:
        reset_tables(conn)
        for table in TABLE_DDL.keys():
            load_csv(conn, table)
    finally:
        conn.close()
    print(f"Database ready at {DB_PATH}")


if __name__ == "__main__":
    main()
