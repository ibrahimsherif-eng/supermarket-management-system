from __future__ import annotations
from database.db_manager import DatabaseManager
from models.data_structures import (
    binary_search_by_name, merge_sort_by_expiry, top_selling, nearest_expiry,
)
from config.settings import LOW_STOCK_THRESHOLD, NEAR_EXPIRY_DAYS
from datetime import date, timedelta


class ProductService:
    def __init__(self):
        self.db = DatabaseManager.instance()

    def all_products(self, only_active=True):
        q = "SELECT * FROM products"
        if only_active:
            q += " WHERE is_active = 1"
        q += " ORDER BY name"
        return self.db.query(q)

    def all_categories(self):
        return self.db.query("SELECT * FROM categories ORDER BY name")

    def search(self, term: str):
        """Uses the same binary-search algorithm as the original CLI project."""
        products = sorted(self.all_products(), key=lambda p: p["name"].lower())
        exact = binary_search_by_name(products, term)
        if exact:
            return [exact]
        term_low = term.lower()
        return [p for p in products if term_low in p["name"].lower()
                or term_low in p["barcode"]]

    def sorted_by_expiry(self):
        return merge_sort_by_expiry(self.all_products())

    def top_selling(self, n=10):
        return top_selling(self.all_products(), n)

    def near_expiry(self, days=NEAR_EXPIRY_DAYS, n=15):
        return nearest_expiry(self.all_products(), n)

    def low_stock(self):
        return self.db.query(
            "SELECT * FROM products WHERE stock <= reorder_level AND is_active = 1 "
            "ORDER BY stock ASC"
        )

    def add_product(self, barcode, name, category_id, supplier_id, price,
                     cost_price, stock, reorder_level, expiry_date):
        self.db.execute(
            "INSERT INTO products(barcode, name, category_id, supplier_id, price, "
            "cost_price, stock, reorder_level, expiry_date, is_active) "
            "VALUES (?,?,?,?,?,?,?,?,?,1)",
            (barcode, name, category_id, supplier_id, price, cost_price,
             stock, reorder_level, expiry_date),
        )

    def update_product(self, product_id, **fields):
        if not fields:
            return
        cols = ", ".join(f"{k} = ?" for k in fields)
        self.db.execute(
            f"UPDATE products SET {cols} WHERE id = ?",
            (*fields.values(), product_id),
        )

    def delete_product(self, product_id):
        # Soft delete so historical orders keep referential integrity.
        self.db.execute("UPDATE products SET is_active = 0 WHERE id = ?", (product_id,))

    def get_by_id(self, product_id):
        return self.db.query_one("SELECT * FROM products WHERE id = ?", (product_id,))
