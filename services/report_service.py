from __future__ import annotations
from database.db_manager import DatabaseManager


class ReportService:
    def __init__(self):
        self.db = DatabaseManager.instance()

    def dashboard_stats(self):
        today_sales = self.db.query_one(
            "SELECT COALESCE(SUM(total),0) as t FROM orders WHERE date(order_date) = date('now')"
        )["t"]
        month_revenue = self.db.query_one(
            "SELECT COALESCE(SUM(total),0) as t FROM orders "
            "WHERE strftime('%Y-%m', order_date) = strftime('%Y-%m', 'now')"
        )["t"]
        products = self.db.query_one("SELECT COUNT(*) as c FROM products WHERE is_active=1")["c"]
        customers = self.db.query_one("SELECT COUNT(*) as c FROM customers")["c"]
        orders = self.db.query_one("SELECT COUNT(*) as c FROM orders")["c"]
        employees = self.db.query_one("SELECT COUNT(*) as c FROM employees")["c"]
        low_stock = self.db.query_one(
            "SELECT COUNT(*) as c FROM products WHERE stock <= reorder_level AND is_active=1"
        )["c"]
        return {
            "today_sales": today_sales, "month_revenue": month_revenue,
            "products": products, "customers": customers, "orders": orders,
            "employees": employees, "low_stock": low_stock,
        }

    def sales_last_n_days(self, n=14):
        return self.db.query(
            """SELECT date(order_date) as d, COALESCE(SUM(total),0) as total
               FROM orders
               WHERE order_date >= datetime('now', ?)
               GROUP BY date(order_date) ORDER BY d""",
            ("-{} days".format(n),),
        )

    def monthly_revenue(self, months=12):
        return self.db.query(
            """SELECT strftime('%Y-%m', order_date) as m, COALESCE(SUM(total),0) as total
               FROM orders
               WHERE order_date >= datetime('now', ?)
               GROUP BY m ORDER BY m""",
            ("-{} months".format(months),),
        )

    def top_products(self, n=10):
        return self.db.query(
            """SELECT p.name, SUM(s.quantity) as units, SUM(s.total) as revenue
               FROM sales s JOIN products p ON p.id = s.product_id
               GROUP BY s.product_id ORDER BY units DESC LIMIT ?""",
            (n,),
        )

    def category_breakdown(self):
        return self.db.query(
            """SELECT c.name as category, COALESCE(SUM(s.total),0) as revenue
               FROM sales s
               JOIN products p ON p.id = s.product_id
               JOIN categories c ON c.id = p.category_id
               GROUP BY c.id ORDER BY revenue DESC LIMIT 10"""
        )

    def customer_stats(self):
        return self.db.query(
            """SELECT c.full_name, COUNT(o.id) as orders, COALESCE(SUM(o.total),0) as spent
               FROM customers c LEFT JOIN orders o ON o.customer_id = c.id
               GROUP BY c.id ORDER BY spent DESC LIMIT 15"""
        )
