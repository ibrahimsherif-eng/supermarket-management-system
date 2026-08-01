from __future__ import annotations
from database.db_manager import DatabaseManager, hash_password


class AuthService:
    def __init__(self):
        self.db = DatabaseManager.instance()

    def login_employee(self, username: str, password: str):
        row = self.db.query_one(
            """SELECT u.id as user_id, u.password_hash, r.name as role, e.*
               FROM users u
               JOIN roles r ON r.id = u.role_id
               JOIN employees e ON e.user_id = u.id
               WHERE u.username = ? AND u.is_active = 1""",
            (username,),
        )
        if row and row["password_hash"] == hash_password(password):
            return dict(row)
        return None

    def login_customer(self, username: str, password: str):
        row = self.db.query_one(
            """SELECT u.id as user_id, u.password_hash, c.*
               FROM users u
               JOIN customers c ON c.user_id = u.id
               WHERE u.username = ? AND u.is_active = 1""",
            (username,),
        )
        if row and row["password_hash"] == hash_password(password):
            return dict(row)
        return None

    def register_customer(self, username, password, full_name, phone, email, address):
        if self.db.query_one("SELECT id FROM users WHERE username=?", (username,)):
            return None, "Username already taken."
        cur = self.db.execute(
            "INSERT INTO users(username, password_hash, role_id) "
            "VALUES (?,?, (SELECT id FROM roles WHERE name='Customer'))",
            (username, hash_password(password)),
        )
        user_id = cur.lastrowid
        cur2 = self.db.execute(
            "INSERT INTO customers(user_id, full_name, phone, email, address) "
            "VALUES (?,?,?,?,?)",
            (user_id, full_name, phone, email, address),
        )
        customer = self.db.query_one("SELECT * FROM customers WHERE id=?", (cur2.lastrowid,))
        return dict(customer), None
