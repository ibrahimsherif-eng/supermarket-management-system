from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTableWidget,
    QTableWidgetItem, QHeaderView, QMessageBox, QComboBox
)

from services.cart_service import CartSession
from services.order_service import OrderService
from config.settings import TAX_RATE


class CartPage(QWidget):
    def __init__(self, customer: dict):
        super().__init__()
        self.customer = customer
        self.session = CartSession("Customer-{}".format(customer.get("id")))
        self.orders = OrderService()
        self._build_ui()

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        root.setSpacing(14)

        title = QLabel("My Cart")
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: white;")
        root.addWidget(title)

        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["Product", "Qty", "Subtotal", ""])
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        root.addWidget(self.table)

        undo_btn = QPushButton("Undo last change")
        undo_btn.clicked.connect(self._undo)
        root.addWidget(undo_btn)

        self.totals_lbl = QLabel()
        self.totals_lbl.setStyleSheet("color:#cfd3dc; font-size:14px;")
        root.addWidget(self.totals_lbl)

        self.method_combo = QComboBox()
        self.method_combo.addItems(["cash", "card", "wallet"])
        root.addWidget(self.method_combo)

        place_btn = QPushButton("Place Order")
        place_btn.setStyleSheet(
            "background-color:#3f8cff; color:white; padding:12px; border-radius:8px; font-weight:700;")
        place_btn.clicked.connect(self._place_order)
        root.addWidget(place_btn)

    def add_product(self, product_row):
        self.session.add(product_row, 1)
        self.refresh()

    def refresh(self):
        items = self.session.items()
        self.table.setRowCount(len(items))
        for r, item in enumerate(items):
            self.table.setItem(r, 0, QTableWidgetItem(item["product"]["name"]))
            self.table.setItem(r, 1, QTableWidgetItem(str(item["quantity"])))
            self.table.setItem(r, 2, QTableWidgetItem("EGP {:.2f}".format(item["subtotal"])))
            rm_btn = QPushButton("Remove")
            rm_btn.clicked.connect(lambda _, pid=item["product"]["id"]: self._remove(pid))
            self.table.setCellWidget(r, 3, rm_btn)

        subtotal = self.session.total()
        tax = subtotal * TAX_RATE
        total = subtotal + tax
        self.totals_lbl.setText(
            "Subtotal: EGP {:.2f}   Tax (14%): EGP {:.2f}   Total: EGP {:.2f}".format(
                subtotal, tax, total))

    def _remove(self, product_id):
        self.session.remove(product_id)
        self.refresh()

    def _undo(self):
        self.session.undo()
        self.refresh()

    def _place_order(self):
        if self.session.cart.is_empty():
            QMessageBox.warning(self, "Empty cart", "Your cart is empty.")
            return
        items = self.session.items()
        order_id, invoice_no, totals = self.orders.checkout(
            items, customer_id=self.customer.get("id"), employee_id=None,
            payment_method=self.method_combo.currentText(),
            amount_paid=totals_total_helper(items),
        )
        QMessageBox.information(
            self, "Order placed",
            "Order {} placed successfully!\nTotal: EGP {:.2f}".format(invoice_no, totals["total"]))
        self.session.clear()
        self.refresh()


def totals_total_helper(items):
    # Customers pay the exact total online (no cash change scenario).
    subtotal = sum(i["subtotal"] for i in items)
    return subtotal * (1 + TAX_RATE)
