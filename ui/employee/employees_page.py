from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QHeaderView
from database.db_manager import DatabaseManager


class EmployeesPage(QWidget):
    def __init__(self):
        super().__init__()
        self.db = DatabaseManager.instance()
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        title = QLabel("Employees")
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: white;")
        root.addWidget(title)

        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["Name", "Position", "Phone", "Email", "Hired"])
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        root.addWidget(self.table)

    def refresh(self):
        rows = self.db.query("SELECT * FROM employees ORDER BY full_name LIMIT 300")
        self.table.setRowCount(len(rows))
        for r, e in enumerate(rows):
            self.table.setItem(r, 0, QTableWidgetItem(e["full_name"]))
            self.table.setItem(r, 1, QTableWidgetItem(e["position"]))
            self.table.setItem(r, 2, QTableWidgetItem(e["phone"] or "-"))
            self.table.setItem(r, 3, QTableWidgetItem(e["email"] or "-"))
            self.table.setItem(r, 4, QTableWidgetItem(str(e["hired_at"] or "-")[:10]))
