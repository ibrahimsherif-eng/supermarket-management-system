from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QHeaderView
from database.db_manager import DatabaseManager


class OrdersPage(QWidget):
    def __init__(self):
        super().__init__()
        self.db = DatabaseManager.instance()
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        title = QLabel("Orders")
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: white;")
        root.addWidget(title)

        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(
            ["Invoice", "Customer", "Employee", "Date", "Status", "Total"])
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        root.addWidget(self.table)

    def refresh(self):
        rows = self.db.query(
            """SELECT o.*, c.full_name as customer_name, e.full_name as employee_name
               FROM orders o
               LEFT JOIN customers c ON c.id = o.customer_id
               LEFT JOIN employees e ON e.id = o.employee_id
               ORDER BY o.order_date DESC LIMIT 300"""
        )
        self.table.setRowCount(len(rows))
        for r, row in enumerate(rows):
            self.table.setItem(r, 0, QTableWidgetItem(row["invoice_no"]))
            self.table.setItem(r, 1, QTableWidgetItem(row["customer_name"] or "Walk-in"))
            self.table.setItem(r, 2, QTableWidgetItem(row["employee_name"] or "-"))
            self.table.setItem(r, 3, QTableWidgetItem(str(row["order_date"])[:16]))
            self.table.setItem(r, 4, QTableWidgetItem(row["status"]))
            self.table.setItem(r, 5, QTableWidgetItem("EGP {:.2f}".format(row["total"])))
