from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QHeaderView
from database.db_manager import DatabaseManager


class SuppliersPage(QWidget):
    def __init__(self):
        super().__init__()
        self.db = DatabaseManager.instance()
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        title = QLabel("Suppliers")
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: white;")
        root.addWidget(title)

        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["Company", "Contact", "Phone", "Email"])
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        root.addWidget(self.table)

    def refresh(self):
        rows = self.db.query("SELECT * FROM suppliers ORDER BY name LIMIT 300")
        self.table.setRowCount(len(rows))
        for r, s in enumerate(rows):
            self.table.setItem(r, 0, QTableWidgetItem(s["name"]))
            self.table.setItem(r, 1, QTableWidgetItem(s["contact_name"] or "-"))
            self.table.setItem(r, 2, QTableWidgetItem(s["phone"] or "-"))
            self.table.setItem(r, 3, QTableWidgetItem(s["email"] or "-"))
