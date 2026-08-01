"""
Seeds a brand-new database with realistic fake data using Faker.

Runs once automatically the first time the app creates supermarket.db.
Volumes are controlled by config.settings.SEED_COUNTS.
"""
from __future__ import annotations
import random
from datetime import date, timedelta

from faker import Faker

from config.settings import SEED_COUNTS, TAX_RATE
from database.db_manager import hash_password

fake = Faker()

GROCERY_CATEGORIES = [
    "Dairy", "Bakery", "Beverages", "Snacks", "Frozen Foods", "Meat & Poultry",
    "Seafood", "Fruits", "Vegetables", "Canned Goods", "Cleaning Supplies",
    "Personal Care", "Baby Products", "Pet Supplies", "Condiments & Sauces",
    "Pasta & Rice", "Cereal", "Spices", "Household", "Health & Wellness",
]

PRODUCT_WORDS = [
    "Milk", "Bread", "Cheese", "Juice", "Butter", "Eggs", "Yogurt", "Chicken",
    "Pasta", "Rice", "Oil", "Sauce", "Coffee", "Tea", "Sugar", "Flour", "Salt",
    "Soap", "Shampoo", "Detergent", "Diapers", "Cereal", "Chocolate", "Chips",
    "Water", "Soda", "Beef", "Fish", "Apple", "Banana", "Tomato", "Onion",
]


def run_seed(conn):
    cur = conn.cursor()
    print("[SEED] Generating realistic demo data - this runs once, please wait...")

    category_ids = _seed_categories(cur, SEED_COUNTS["categories"])
    supplier_ids = _seed_suppliers(cur, SEED_COUNTS["suppliers"])
    product_ids = _seed_products(cur, SEED_COUNTS["products"], category_ids, supplier_ids)
    customer_ids = _seed_customers(cur, SEED_COUNTS["customers"])
    employee_ids = _seed_employees(cur, SEED_COUNTS["employees"])
    _seed_orders(cur, SEED_COUNTS["orders"], customer_ids, employee_ids,
                 product_ids, SEED_COUNTS["order_items_per_order"])

    conn.commit()
    print("[SEED] Done: {} products, {} customers, {} orders.".format(
        len(product_ids), len(customer_ids), SEED_COUNTS["orders"]))


def _seed_categories(cur, n):
    names = GROCERY_CATEGORIES[:n] if n <= len(GROCERY_CATEGORIES) else GROCERY_CATEGORIES
    ids = []
    for name in names:
        cur.execute("INSERT OR IGNORE INTO categories(name, description) VALUES (?,?)",
                    (name, fake.sentence(nb_words=8)))
        cur.execute("SELECT id FROM categories WHERE name=?", (name,))
        ids.append(cur.fetchone()["id"])
    return ids


def _seed_suppliers(cur, n):
    ids = []
    for _ in range(n):
        cur.execute(
            "INSERT INTO suppliers(name, contact_name, phone, email, address) "
            "VALUES (?,?,?,?,?)",
            (fake.company(), fake.name(), fake.phone_number()[:20],
             fake.company_email(), fake.address().replace("\n", ", "))
        )
        ids.append(cur.lastrowid)
    return ids


def _seed_products(cur, n, category_ids, supplier_ids):
    ids = []
    for i in range(n):
        name = "{} {}".format(random.choice(PRODUCT_WORDS), fake.word().capitalize())
        barcode = "2{0:012d}".format(i + 1)
        price = round(random.uniform(5, 250), 2)
        cost = round(price * random.uniform(0.55, 0.8), 2)
        stock = random.randint(0, 400)
        days_to_expiry = random.randint(-5, 365)   # a few already expired, realistic
        expiry = date.today() + timedelta(days=days_to_expiry)
        sales = random.randint(0, 800)
        cur.execute(
            "INSERT INTO products(barcode, name, category_id, supplier_id, price, "
            "cost_price, stock, reorder_level, expiry_date, sales, is_active) "
            "VALUES (?,?,?,?,?,?,?,?,?,?,1)",
            (barcode, name, random.choice(category_ids), random.choice(supplier_ids),
             price, cost, stock, random.randint(5, 30), expiry.isoformat(), sales)
        )
        ids.append(cur.lastrowid)
    return ids


def _seed_customers(cur, n):
    ids = []
    for _ in range(n):
        full_name = fake.name()
        username = (full_name.lower().replace(" ", ".") + str(random.randint(1, 999)))
        cur.execute(
            "INSERT INTO users(username, password_hash, role_id) "
            "VALUES (?,?, (SELECT id FROM roles WHERE name='Customer'))",
            (username, hash_password("password123"))
        )
        user_id = cur.lastrowid
        cur.execute(
            "INSERT INTO customers(user_id, full_name, phone, email, address, loyalty_points) "
            "VALUES (?,?,?,?,?,?)",
            (user_id, full_name, fake.phone_number()[:20], fake.email(),
             fake.address().replace("\n", ", "), random.randint(0, 500))
        )
        ids.append(cur.lastrowid)
    return ids


EMPLOYEE_POSITIONS = ["Cashier", "Stock Clerk", "Manager", "Supervisor", "Sales Associate"]


def _seed_employees(cur, n):
    ids = []
    for _ in range(n):
        full_name = fake.name()
        username = (full_name.lower().replace(" ", ".") + str(random.randint(1, 999)))
        cur.execute(
            "INSERT INTO users(username, password_hash, role_id) "
            "VALUES (?,?, (SELECT id FROM roles WHERE name='Cashier'))",
            (username, hash_password("password123"))
        )
        user_id = cur.lastrowid
        cur.execute(
            "INSERT INTO employees(user_id, full_name, position, phone, email, hired_at, salary) "
            "VALUES (?,?,?,?,?,?,?)",
            (user_id, full_name, random.choice(EMPLOYEE_POSITIONS),
             fake.phone_number()[:20], fake.email(),
             fake.date_between(start_date="-5y", end_date="today").isoformat(),
             round(random.uniform(4000, 15000), 2))
        )
        ids.append(cur.lastrowid)
    return ids


def _seed_orders(cur, n, customer_ids, employee_ids, product_ids, items_range):
    # Pre-fetch product price map to avoid repeated lookups.
    cur.execute("SELECT id, price FROM products")
    price_map = {row["id"]: row["price"] for row in cur.fetchall()}

    for i in range(n):
        customer_id = random.choice(customer_ids)
        employee_id = random.choice(employee_ids)
        order_date = fake.date_time_between(start_date="-2y", end_date="now")
        invoice_no = "INV-{:07d}".format(i + 1)

        n_items = random.randint(*items_range)
        chosen_products = random.sample(product_ids, k=min(n_items, len(product_ids)))

        subtotal = 0.0
        line_items = []
        for pid in chosen_products:
            qty = random.randint(1, 6)
            unit_price = price_map[pid]
            line_total = round(unit_price * qty, 2)
            subtotal += line_total
            line_items.append((pid, qty, unit_price, line_total))

        discount = round(subtotal * random.choice([0, 0, 0, 0.05, 0.1]), 2)
        taxable = subtotal - discount
        tax = round(taxable * TAX_RATE, 2)
        total = round(taxable + tax, 2)

        cur.execute(
            "INSERT INTO orders(invoice_no, customer_id, employee_id, order_date, "
            "subtotal, discount, tax, total, status, payment_method) "
            "VALUES (?,?,?,?,?,?,?,?,?,?)",
            (invoice_no, customer_id, employee_id, order_date.isoformat(),
             round(subtotal, 2), discount, tax, total, "completed",
             random.choice(["cash", "card", "wallet"]))
        )
        order_id = cur.lastrowid

        for pid, qty, unit_price, line_total in line_items:
            cur.execute(
                "INSERT INTO order_items(order_id, product_id, quantity, unit_price, line_total) "
                "VALUES (?,?,?,?,?)",
                (order_id, pid, qty, unit_price, line_total)
            )
            cur.execute(
                "INSERT INTO sales(order_id, product_id, quantity, total, sale_date) "
                "VALUES (?,?,?,?,?)",
                (order_id, pid, qty, line_total, order_date.isoformat())
            )

        cur.execute(
            "INSERT INTO payments(order_id, amount_paid, change_due, method, paid_at) "
            "VALUES (?,?,?,?,?)",
            (order_id, total, 0, random.choice(["cash", "card", "wallet"]),
             order_date.isoformat())
        )

        if i % 500 == 0 and i > 0:
            print("[SEED]   {} / {} orders...".format(i, n))
