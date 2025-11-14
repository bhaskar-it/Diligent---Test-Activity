import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
random.seed(42)

COUNTRIES = ["US", "IN", "UK", "DE", "CA", "AU"]
CATEGORIES = ["Electronics", "Apparel", "Home", "Beauty", "Sports"]
PAYMENT_METHODS = ["card", "upi", "wallet", "cod"]
ORDER_STATUS = ["created", "packed", "shipped", "delivered", "cancelled"]
SEGMENTS = ["new", "loyal", "churn_risk"]

NUM_USERS = 200
NUM_PRODUCTS = 60
NUM_ORDERS = 400


def random_date_within(days: int) -> datetime:
    return datetime.now() - timedelta(days=random.randint(0, days))


def generate_users():
    users = []
    for user_id in range(1, NUM_USERS + 1):
        name = f"User {user_id:03d}"
        email = f"user{user_id:03d}@example.com"
        signup_date = random_date_within(600)
        segment = random.choices(SEGMENTS, weights=[0.5, 0.3, 0.2])[0]
        users.append(
            {
                "user_id": user_id,
                "name": name,
                "email": email,
                "signup_date": signup_date.strftime("%Y-%m-%d"),
                "segment": segment,
            }
        )
    return users


def generate_products():
    products = []
    for product_id in range(1, NUM_PRODUCTS + 1):
        category = random.choice(CATEGORIES)
        name = f"{category} Product {product_id:03d}"
        unit_price = round(random.uniform(10, 500), 2)
        inventory = random.randint(10, 500)
        products.append(
            {
                "product_id": product_id,
                "name": name,
                "category": category,
                "unit_price": unit_price,
                "inventory": inventory,
            }
        )
    return products


def generate_orders(users):
    orders = []
    for order_id in range(1, NUM_ORDERS + 1):
        user_id = random.choice(users)["user_id"]
        order_date = random_date_within(180)
        status = random.choices(ORDER_STATUS, weights=[0.2, 0.2, 0.2, 0.35, 0.05])[0]
        country = random.choice(COUNTRIES)
        orders.append(
            {
                "order_id": order_id,
                "user_id": user_id,
                "order_date": order_date.strftime("%Y-%m-%d"),
                "status": status,
                "shipping_country": country,
            }
        )
    return orders


def generate_order_items(orders, products):
    order_items = []
    oid = 1
    for order in orders:
        num_items = random.randint(1, 4)
        sampled_products = random.sample(products, k=num_items)
        for prod in sampled_products:
            qty = random.randint(1, 3)
            price = prod["unit_price"] * random.uniform(0.9, 1.1)
            order_items.append(
                {
                    "order_item_id": oid,
                    "order_id": order["order_id"],
                    "product_id": prod["product_id"],
                    "quantity": qty,
                    "item_price": round(price, 2),
                }
            )
            oid += 1
    return order_items


def generate_payments(orders, order_items):
    totals = {}
    for item in order_items:
        totals.setdefault(item["order_id"], 0)
        totals[item["order_id"]] += item["quantity"] * item["item_price"]

    payments = []
    for order in orders:
        amount = round(totals.get(order["order_id"], 0) * random.uniform(0.95, 1.05), 2)
        payment_date = datetime.strptime(order["order_date"], "%Y-%m-%d") + timedelta(days=random.randint(0, 5))
        method = random.choice(PAYMENT_METHODS)
        status = "paid" if order["status"] != "cancelled" else random.choice(["paid", "failed"])
        payments.append(
            {
                "payment_id": len(payments) + 1,
                "order_id": order["order_id"],
                "payment_date": payment_date.strftime("%Y-%m-%d"),
                "amount": amount,
                "method": method,
                "status": status,
            }
        )
    return payments


def write_csv(filename, rows, headers):
    path = DATA_DIR / filename
    DATA_DIR.mkdir(exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
    return path


def main():
    users = generate_users()
    products = generate_products()
    orders = generate_orders(users)
    order_items = generate_order_items(orders, products)
    payments = generate_payments(orders, order_items)

    file_map = {
        "users.csv": (users, users[0].keys()),
        "products.csv": (products, products[0].keys()),
        "orders.csv": (orders, orders[0].keys()),
        "order_items.csv": (order_items, order_items[0].keys()),
        "payments.csv": (payments, payments[0].keys()),
    }

    for filename, (rows, headers) in file_map.items():
        write_csv(filename, rows, headers)
        print(f"Wrote {filename} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
