from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableWidget, QTableWidgetItem, QHeaderView, QComboBox, QDialog, QFormLayout,
    QDoubleSpinBox, QSpinBox, QDateEdit, QMessageBox
)
from PySide6.QtCore import Qt, QDate

from services.product_service import ProductService


class ProductDialog(QDialog):
    def __init__(self, categories, product=None, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Edit Product" if product else "Add Product")
        self.setFixedWidth(360)
        form = QFormLayout(self)

        self.barcode = QLineEdit(product["barcode"] if product else "")
        self.name = QLineEdit(product["name"] if product else "")
        self.category = QComboBox()
        for c in categories:
            self.category.addItem(c["name"], c["id"])
        if product:
            idx = self.category.findData(product["category_id"])
            if idx >= 0:
                self.category.setCurrentIndex(idx)

        self.price = QDoubleSpinBox(); self.price.setMaximum(100000); self.price.setPrefix("EGP ")
        self.stock = QSpinBox(); self.stock.setMaximum(100000)
        self.reorder = QSpinBox(); self.reorder.setMaximum(1000)
        self.expiry = QDateEdit(QDate.currentDate().addDays(30))
        self.expiry.setCalendarPopup(True)

        if product:
            self.price.setValue(product["price"])
            self.stock.setValue(product["stock"])
            self.reorder.setValue(product["reorder_level"])
            if product["expiry_date"]:
                self.expiry.setDate(QDate.fromString(product["expiry_date"], "yyyy-MM-dd"))

        form.addRow("Barcode", self.barcode)
        form.addRow("Name", self.name)
        form.addRow("Category", self.category)
        form.addRow("Price", self.price)
        form.addRow("Stock", self.stock)
        form.addRow("Reorder level", self.reorder)
        form.addRow("Expiry date", self.expiry)

        save_btn = QPushButton("Save")
        save_btn.clicked.connect(self.accept)
        form.addRow(save_btn)

    def data(self):
        return dict(
            barcode=self.barcode.text().strip(),
            name=self.name.text().strip(),
            category_id=self.category.currentData(),
            price=self.price.value(),
            stock=self.stock.value(),
            reorder_level=self.reorder.value(),
            expiry_date=self.expiry.date().toString("yyyy-MM-dd"),
        )


class ProductsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.service = ProductService()
        self._build_ui()

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        root.setSpacing(14)

        header = QHBoxLayout()
        title = QLabel("Products")
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: white;")
        header.addWidget(title)
        header.addStretch()

        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search by name or barcode (binary search)...")
        self.search_box.setFixedWidth(280)
        self.search_box.returnPressed.connect(self.refresh)
        header.addWidget(self.search_box)

        self.sort_combo = QComboBox()
        self.sort_combo.addItems(["Name (A-Z)", "Expiry date (Merge Sort)", "Top selling (Max-Heap)",
                                   "Near expiry (Min-Heap)", "Low stock"])
        self.sort_combo.currentIndexChanged.connect(self.refresh)
        header.addWidget(self.sort_combo)

        add_btn = QPushButton("+ Add Product")
        add_btn.setStyleSheet("background-color:#3f8cff; color:white; padding:8px 14px; border-radius:8px;")
        add_btn.clicked.connect(self._add_product)
        header.addWidget(add_btn)

        root.addLayout(header)

        self.table = QTableWidget(0, 8)
        self.table.setHorizontalHeaderLabels(
            ["Barcode", "Name", "Price", "Stock", "Expiry", "Sales", "Status", ""])
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        root.addWidget(self.table)

    def refresh(self):
        term = self.search_box.text().strip()
        mode = self.sort_combo.currentText()

        if term:
            products = self.service.search(term)
        elif mode.startswith("Expiry"):
            products = self.service.sorted_by_expiry()
        elif mode.startswith("Top selling"):
            products = self.service.top_selling(30)
        elif mode.startswith("Near expiry"):
            products = self.service.near_expiry()
        elif mode.startswith("Low stock"):
            products = self.service.low_stock()
        else:
            products = self.service.all_products()

        self.table.setRowCount(len(products))
        for r, p in enumerate(products):
            self.table.setItem(r, 0, QTableWidgetItem(p["barcode"]))
            self.table.setItem(r, 1, QTableWidgetItem(p["name"]))
            self.table.setItem(r, 2, QTableWidgetItem("EGP {:.2f}".format(p["price"])))
            self.table.setItem(r, 3, QTableWidgetItem(str(p["stock"])))
            self.table.setItem(r, 4, QTableWidgetItem(p["expiry_date"] or "-"))
            self.table.setItem(r, 5, QTableWidgetItem(str(p["sales"])))

            status = "Low stock" if p["stock"] <= p["reorder_level"] else "OK"
            status_item = QTableWidgetItem(status)
            if status == "Low stock":
                status_item.setForeground(Qt.red)
            self.table.setItem(r, 6, status_item)

            actions = QWidget()
            lay = QHBoxLayout(actions); lay.setContentsMargins(0, 0, 0, 0)
            edit_btn = QPushButton("Edit")
            del_btn = QPushButton("Delete")
            edit_btn.clicked.connect(lambda _, pid=p["id"]: self._edit_product(pid))
            del_btn.clicked.connect(lambda _, pid=p["id"]: self._delete_product(pid))
            lay.addWidget(edit_btn); lay.addWidget(del_btn)
            self.table.setCellWidget(r, 7, actions)

    def _add_product(self):
        categories = self.service.all_categories()
        dlg = ProductDialog(categories, parent=self)
        if dlg.exec():
            d = dlg.data()
            self.service.add_product(d["barcode"], d["name"], d["category_id"], None,
                                      d["price"], d["price"] * 0.7, d["stock"],
                                      d["reorder_level"], d["expiry_date"])
            self.refresh()

    def _edit_product(self, product_id):
        product = self.service.get_by_id(product_id)
        categories = self.service.all_categories()
        dlg = ProductDialog(categories, product=product, parent=self)
        if dlg.exec():
            d = dlg.data()
            self.service.update_product(product_id, **d)
            self.refresh()

    def _delete_product(self, product_id):
        if QMessageBox.question(self, "Confirm", "Remove this product?") == QMessageBox.Yes:
            self.service.delete_product(product_id)
            self.refresh()
