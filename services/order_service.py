from __future__ import annotations
import random
from database.db_manager import DatabaseManager
from config.settings import TAX_RATE


class OrderService:
    def __init__(self):
        self.db = DatabaseManager.instance()

    def next_invoice_no(self):
        row = self.db.query_one("SELECT COUNT(*) as c FROM orders")
        return "INV-{:07d}".format(row["c"] + 1)

    def checkout(self, cart_items, customer_id=None, employee_id=None,
                 discount_pct=0.0, payment_method="cash", amount_paid=None):
        """
        cart_items: list of {"product": row-dict, "quantity": int, "subtotal": float}
        Returns (order_id, invoice_no, totals dict).
        """
        subtotal = sum(i["subtotal"] for i in cart_items)
        discount = round(subtotal * discount_pct, 2)
        taxable = subtotal - discount
        tax = round(taxable * TAX_RATE, 2)
        total = round(taxable + tax, 2)
        invoice_no = self.next_invoice_no()

        cur = self.db.execute(
            "INSERT INTO orders(invoice_no, customer_id, employee_id, subtotal, "
            "discount, tax, total, status, payment_method) "
            "VALUES (?,?,?,?,?,?,?, 'completed', ?)",
            (invoice_no, customer_id, employee_id, subtotal, discount, tax,
             total, payment_method),
        )
        order_id = cur.lastrowid

        for item in cart_items:
            product = item["product"]
            qty = item["quantity"]
            self.db.execute(
                "INSERT INTO order_items(order_id, product_id, quantity, unit_price, line_total) "
                "VALUES (?,?,?,?,?)",
                (order_id, product["id"], qty, product["price"], item["subtotal"]),
            )
            self.db.execute(
                "INSERT INTO sales(order_id, product_id, quantity, total) VALUES (?,?,?,?)",
                (order_id, product["id"], qty, item["subtotal"]),
            )
            self.db.execute(
                "UPDATE products SET stock = MAX(stock - ?, 0), sales = sales + ? WHERE id = ?",
                (qty, qty, product["id"]),
            )

        change_due = 0.0
        if amount_paid is not None:
            change_due = round(max(amount_paid - total, 0), 2)
        self.db.execute(
            "INSERT INTO payments(order_id, amount_paid, change_due, method) VALUES (?,?,?,?)",
            (order_id, amount_paid if amount_paid is not None else total, change_due, payment_method),
        )

        return order_id, invoice_no, {
            "subtotal": subtotal, "discount": discount, "tax": tax,
            "total": total, "change_due": change_due,
        }

    def orders_for_customer(self, customer_id):
        return self.db.query(
            "SELECT * FROM orders WHERE customer_id = ? ORDER BY order_date DESC",
            (customer_id,),
        )

    def order_items(self, order_id):
        return self.db.query(
            """SELECT oi.*, p.name as product_name FROM order_items oi
               JOIN products p ON p.id = oi.product_id WHERE oi.order_id = ?""",
            (order_id,),
        )

    def recent_orders(self, limit=15):
        return self.db.query(
            """SELECT o.*, c.full_name as customer_name FROM orders o
               LEFT JOIN customers c ON c.id = o.customer_id
               ORDER BY o.order_date DESC LIMIT ?""",
            (limit,),
        )
