from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableWidget, QTableWidgetItem, QHeaderView, QComboBox, QMessageBox
)

from services.product_service import ProductService


class BrowsePage(QWidget):
    def __init__(self, customer: dict, cart_page):
        super().__init__()
        self.customer = customer
        self.cart_page = cart_page
        self.products = ProductService()
        self._build_ui()

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        root.setSpacing(14)

        header = QHBoxLayout()
        title = QLabel("Browse Products")
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: white;")
        header.addWidget(title)
        header.addStretch()

        self.category_combo = QComboBox()
        self.category_combo.addItem("All categories", None)
        for c in self.products.all_categories():
            self.category_combo.addItem(c["name"], c["id"])
        self.category_combo.currentIndexChanged.connect(self._reload)
        header.addWidget(self.category_combo)

        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search products...")
        self.search_box.returnPressed.connect(self._reload)
        header.addWidget(self.search_box)
        root.addLayout(header)

        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["Product", "Price", "Stock", "Expiry", ""])
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        root.addWidget(self.table)

    def refresh(self):
        self._reload()

    def _reload(self):
        term = self.search_box.text().strip()
        category_id = self.category_combo.currentData()
        if term:
            products = self.products.search(term)
        else:
            products = self.products.all_products()
        if category_id:
            products = [p for p in products if p["category_id"] == category_id]

        self.table.setRowCount(len(products))
        for r, p in enumerate(products):
            self.table.setItem(r, 0, QTableWidgetItem(p["name"]))
            self.table.setItem(r, 1, QTableWidgetItem("EGP {:.2f}".format(p["price"])))
            self.table.setItem(r, 2, QTableWidgetItem(str(p["stock"])))
            self.table.setItem(r, 3, QTableWidgetItem(p["expiry_date"] or "-"))
            add_btn = QPushButton("Add to cart")
            add_btn.clicked.connect(lambda _, pid=p["id"]: self._add_to_cart(pid))
            self.table.setCellWidget(r, 4, add_btn)

    def _add_to_cart(self, product_id):
        product = self.products.get_by_id(product_id)
        if product["stock"] <= 0:
            QMessageBox.warning(self, "Out of stock", "This product is currently out of stock.")
            return
        self.cart_page.add_product(product)
        QMessageBox.information(self, "Added", "'{}' added to your cart.".format(product["name"]))
