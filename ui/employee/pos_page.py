from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableWidget, QTableWidgetItem, QHeaderView, QDoubleSpinBox, QMessageBox,
    QComboBox, QTextEdit, QDialog
)
from PySide6.QtCore import Qt

from services.product_service import ProductService
from services.cart_service import CartSession
from services.order_service import OrderService
from config.settings import TAX_RATE


class ReceiptDialog(QDialog):
    def __init__(self, text, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Receipt")
        self.setFixedSize(380, 480)
        lay = QVBoxLayout(self)
        box = QTextEdit(); box.setReadOnly(True); box.setPlainText(text)
        box.setStyleSheet("font-family: monospace;")
        lay.addWidget(box)
        close = QPushButton("Close"); close.clicked.connect(self.accept)
        lay.addWidget(close)


class POSPage(QWidget):
    def __init__(self, employee: dict):
        super().__init__()
        self.employee = employee
        self.products = ProductService()
        self.orders = OrderService()
        self.session = CartSession("POS")
        self._build_ui()

    def _build_ui(self):
        root = QHBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        root.setSpacing(18)

        left = QVBoxLayout()
        title = QLabel("Point of Sale")
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: white;")
        left.addWidget(title)

        search_row = QHBoxLayout()
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Scan barcode or search product name, press Enter")
        self.search_box.returnPressed.connect(self._search)
        search_row.addWidget(self.search_box)
        left.addLayout(search_row)

        self.results_table = QTableWidget(0, 4)
        self.results_table.setHorizontalHeaderLabels(["Name", "Price", "Stock", ""])
        self.results_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.results_table.verticalHeader().setVisible(False)
        left.addWidget(self.results_table)

        root.addLayout(left, 3)

        right = QVBoxLayout()
        cart_title = QLabel("Cart")
        cart_title.setStyleSheet("font-size: 18px; font-weight: 700; color: white;")
        right.addWidget(cart_title)

        self.cart_table = QTableWidget(0, 4)
        self.cart_table.setHorizontalHeaderLabels(["Product", "Qty", "Subtotal", ""])
        self.cart_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.cart_table.verticalHeader().setVisible(False)
        right.addWidget(self.cart_table)

        undo_btn = QPushButton("Undo last cart action")
        undo_btn.clicked.connect(self._undo)
        right.addWidget(undo_btn)

        totals_row = QHBoxLayout()
        self.discount_box = QDoubleSpinBox()
        self.discount_box.setSuffix(" % discount")
        self.discount_box.setMaximum(100)
        self.discount_box.valueChanged.connect(self._refresh_totals)
        totals_row.addWidget(self.discount_box)
        right.addLayout(totals_row)

        self.totals_lbl = QLabel()
        self.totals_lbl.setStyleSheet("color: #cfd3dc; font-size: 13px;")
        right.addWidget(self.totals_lbl)

        pay_row = QHBoxLayout()
        self.method_combo = QComboBox()
        self.method_combo.addItems(["cash", "card", "wallet"])
        pay_row.addWidget(self.method_combo)

        self.amount_paid = QDoubleSpinBox()
        self.amount_paid.setMaximum(1000000)
        self.amount_paid.setPrefix("Paid EGP ")
        pay_row.addWidget(self.amount_paid)
        right.addLayout(pay_row)

        checkout_btn = QPushButton("Checkout")
        checkout_btn.setStyleSheet(
            "background-color:#3f8cff; color:white; padding:12px; border-radius:8px; font-weight:700;")
        checkout_btn.clicked.connect(self._checkout)
        right.addWidget(checkout_btn)

        root.addLayout(right, 2)

    def refresh(self):
        self._render_cart()

    def _search(self):
        term = self.search_box.text().strip()
        results = self.products.search(term) if term else self.products.all_products()[:25]
        self.results_table.setRowCount(len(results))
        for r, p in enumerate(results):
            self.results_table.setItem(r, 0, QTableWidgetItem(p["name"]))
            self.results_table.setItem(r, 1, QTableWidgetItem("EGP {:.2f}".format(p["price"])))
            self.results_table.setItem(r, 2, QTableWidgetItem(str(p["stock"])))
            add_btn = QPushButton("Add")
            add_btn.clicked.connect(lambda _, pid=p["id"]: self._add_to_cart(pid))
            self.results_table.setCellWidget(r, 3, add_btn)

    def _add_to_cart(self, product_id):
        product = self.products.get_by_id(product_id)
        if product["stock"] <= 0:
            QMessageBox.warning(self, "Out of stock", "This product has no stock left.")
            return
        self.session.add(product, 1)
        self._render_cart()

    def _undo(self):
        self.session.undo()
        self._render_cart()

    def _render_cart(self):
        items = self.session.items()
        self.cart_table.setRowCount(len(items))
        for r, item in enumerate(items):
            self.cart_table.setItem(r, 0, QTableWidgetItem(item["product"]["name"]))
            self.cart_table.setItem(r, 1, QTableWidgetItem(str(item["quantity"])))
            self.cart_table.setItem(r, 2, QTableWidgetItem("EGP {:.2f}".format(item["subtotal"])))
            rm_btn = QPushButton("x")
            rm_btn.clicked.connect(lambda _, pid=item["product"]["id"]: self._remove(pid))
            self.cart_table.setCellWidget(r, 3, rm_btn)
        self._refresh_totals()

    def _remove(self, product_id):
        self.session.remove(product_id)
        self._render_cart()

    def _refresh_totals(self):
        subtotal = self.session.total()
        discount = subtotal * (self.discount_box.value() / 100)
        taxable = subtotal - discount
        tax = taxable * TAX_RATE
        total = taxable + tax
        self.totals_lbl.setText(
            "Subtotal: EGP {:.2f}   Discount: EGP {:.2f}   Tax (14%): EGP {:.2f}   "
            "Total: EGP {:.2f}".format(subtotal, discount, tax, total)
        )
        self.amount_paid.setMinimum(0)
        if self.amount_paid.value() < total:
            self.amount_paid.setValue(total)

    def _checkout(self):
        if self.session.cart.is_empty():
            QMessageBox.warning(self, "Empty cart", "Add at least one product first.")
            return
        items = self.session.items()
        order_id, invoice_no, totals = self.orders.checkout(
            items, customer_id=None, employee_id=self.employee.get("id"),
            discount_pct=self.discount_box.value() / 100,
            payment_method=self.method_combo.currentText(),
            amount_paid=self.amount_paid.value(),
        )
        receipt = self._build_receipt_text(invoice_no, items, totals)
        ReceiptDialog(receipt, self).exec()

        self.session.clear()
        self.discount_box.setValue(0)
        self._render_cart()
        self._search()

    def _build_receipt_text(self, invoice_no, items, totals):
        lines = ["=" * 40, "SUPERMARKET RECEIPT".center(40), "=" * 40,
                 "Invoice: " + invoice_no, "-" * 40]
        for item in items:
            lines.append("{:<20}{:>3} x {:>6.2f} = {:>7.2f}".format(
                item["product"]["name"][:20], item["quantity"],
                item["product"]["price"], item["subtotal"]))
        lines += ["-" * 40,
                  "Subtotal: EGP {:.2f}".format(totals["subtotal"]),
                  "Discount: EGP {:.2f}".format(totals["discount"]),
                  "Tax:      EGP {:.2f}".format(totals["tax"]),
                  "TOTAL:    EGP {:.2f}".format(totals["total"]),
                  "Change:   EGP {:.2f}".format(totals["change_due"]),
                  "=" * 40, "Thank you for shopping with us!"]
        return "\n".join(lines)
