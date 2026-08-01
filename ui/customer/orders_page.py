from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QHeaderView
from services.order_service import OrderService


class CustomerOrdersPage(QWidget):
    def __init__(self, customer: dict):
        super().__init__()
        self.customer = customer
        self.orders = OrderService()
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        title = QLabel("Order History")
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: white;")
        root.addWidget(title)

        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["Invoice", "Date", "Status", "Total"])
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        root.addWidget(self.table)

    def refresh(self):
        rows = self.orders.orders_for_customer(self.customer.get("id"))
        self.table.setRowCount(len(rows))
        for r, row in enumerate(rows):
            self.table.setItem(r, 0, QTableWidgetItem(row["invoice_no"]))
            self.table.setItem(r, 1, QTableWidgetItem(str(row["order_date"])[:16]))
            self.table.setItem(r, 2, QTableWidgetItem(row["status"]))
            self.table.setItem(r, 3, QTableWidgetItem("EGP {:.2f}".format(row["total"])))
