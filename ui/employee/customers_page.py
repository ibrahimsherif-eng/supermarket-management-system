from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QTableWidget,
    QTableWidgetItem, QHeaderView
)
from database.db_manager import DatabaseManager


class CustomersPage(QWidget):
    def __init__(self):
        super().__init__()
        self.db = DatabaseManager.instance()
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)

        header = QHBoxLayout()
        title = QLabel("Customers")
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: white;")
        header.addWidget(title)
        header.addStretch()
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search by name...")
        self.search_box.textChanged.connect(self.refresh)
        header.addWidget(self.search_box)
        root.addLayout(header)

        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["Name", "Phone", "Email", "Loyalty Pts", "Joined"])
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        root.addWidget(self.table)

    def refresh(self):
        term = self.search_box.text().strip()
        if term:
            rows = self.db.query(
                "SELECT * FROM customers WHERE full_name LIKE ? ORDER BY full_name LIMIT 300",
                ("%" + term + "%",))
        else:
            rows = self.db.query("SELECT * FROM customers ORDER BY full_name LIMIT 300")
        self.table.setRowCount(len(rows))
        for r, c in enumerate(rows):
            self.table.setItem(r, 0, QTableWidgetItem(c["full_name"]))
            self.table.setItem(r, 1, QTableWidgetItem(c["phone"] or "-"))
            self.table.setItem(r, 2, QTableWidgetItem(c["email"] or "-"))
            self.table.setItem(r, 3, QTableWidgetItem(str(c["loyalty_points"])))
            self.table.setItem(r, 4, QTableWidgetItem(str(c["joined_at"])[:10]))
