"""
Database connection manager.

Responsible for:
  - Creating the SQLite file + schema on first run
  - Providing a single shared connection (row_factory = sqlite3.Row)
  - Seeding the database with Faker data the first time it's created
  - Ensuring the default administrator account always exists
"""
from __future__ import annotations
import hashlib
import os
import sqlite3

from config.settings import DATABASE_PATH, DEFAULT_ADMIN_USERNAME, DEFAULT_ADMIN_PASSWORD


def hash_password(raw: str) -> str:
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


class DatabaseManager:
    """Thin wrapper around a single sqlite3 connection for the whole app."""

    _instance: "DatabaseManager | None" = None

    def __init__(self):
        is_new = not os.path.exists(DATABASE_PATH)
        self.conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys = ON;")
        self._create_schema()
        if is_new:
            self._first_run_setup()
        else:
            self._ensure_default_admin()

    # -- singleton accessor -------------------------------------------------
    @classmethod
    def instance(cls) -> "DatabaseManager":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    # -- schema ---------------------------------------------------------------
    def _create_schema(self):
        schema_path = os.path.join(os.path.dirname(__file__), "schema.sql")
        with open(schema_path, "r", encoding="utf-8") as f:
            self.conn.executescript(f.read())
        self.conn.commit()
        self._ensure_roles()

    def _ensure_roles(self):
        roles = ["Admin", "Manager", "Cashier", "Customer"]
        cur = self.conn.cursor()
        for r in roles:
            cur.execute("INSERT OR IGNORE INTO roles(name) VALUES (?)", (r,))
        self.conn.commit()

    def _ensure_default_admin(self):
        cur = self.conn.cursor()
        cur.execute("SELECT id FROM users WHERE username = ?", (DEFAULT_ADMIN_USERNAME,))
        if cur.fetchone() is None:
            self._insert_admin()

    def _insert_admin(self):
        cur = self.conn.cursor()
        cur.execute("SELECT id FROM roles WHERE name = 'Admin'")
        role_id = cur.fetchone()["id"]
        cur.execute(
            "INSERT INTO users(username, password_hash, role_id) VALUES (?,?,?)",
            (DEFAULT_ADMIN_USERNAME, hash_password(DEFAULT_ADMIN_PASSWORD), role_id),
        )
        user_id = cur.lastrowid
        cur.execute(
            "INSERT INTO employees(user_id, full_name, position, hired_at) "
            "VALUES (?,?,?, datetime('now'))",
            (user_id, DEFAULT_ADMIN_USERNAME, "Administrator"),
        )
        self.conn.commit()

    def _first_run_setup(self):
        """Runs once, right after the schema is created for a brand new DB."""
        self._insert_admin()
        from seed.seeder import run_seed
        run_seed(self.conn)

    # -- convenience helpers --------------------------------------------------
    def execute(self, query: str, params: tuple = ()):
        cur = self.conn.cursor()
        cur.execute(query, params)
        self.conn.commit()
        return cur

    def query(self, query: str, params: tuple = ()):
        cur = self.conn.cursor()
        cur.execute(query, params)
        return cur.fetchall()

    def query_one(self, query: str, params: tuple = ()):
        cur = self.conn.cursor()
        cur.execute(query, params)
        return cur.fetchone()
