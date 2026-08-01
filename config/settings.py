"""Application-wide configuration constants."""
from __future__ import annotations
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE_PATH = os.path.join(BASE_DIR, "supermarket.db")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

APP_NAME = "Supermarket Management System"
APP_VERSION = "2.0.0"

# Default administrator account, auto-created on first run.
DEFAULT_ADMIN_USERNAME = "Ibrahim Sherif"
DEFAULT_ADMIN_PASSWORD = "1975"

# Seed data volume (matches the requested realistic dataset size).
SEED_COUNTS = {
    "categories": 50,
    "products": 500,
    "customers": 300,
    "employees": 25,
    "suppliers": 80,
    "orders": 5000,
    "order_items_per_order": (1, 5),   # random range -> ~15,000 rows total
}

TAX_RATE = 0.14          # 14% VAT (Egypt standard rate)
NEAR_EXPIRY_DAYS = 5
LOW_STOCK_THRESHOLD = 10
