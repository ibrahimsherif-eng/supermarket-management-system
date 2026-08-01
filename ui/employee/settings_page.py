import shutil
from datetime import datetime

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTableWidget,
    QTableWidgetItem, QHeaderView, QFileDialog, QMessageBox
)

from database.db_manager import DatabaseManager
from config.settings import DATABASE_PATH


class SettingsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.db = DatabaseManager.instance()
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        root.setSpacing(16)

        title = QLabel("Settings")
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: white;")
        root.addWidget(title)

        theme_lbl = QLabel("Theme: Dark (default)")
        theme_lbl.setStyleSheet("color:#cfd3dc;")
        root.addWidget(theme_lbl)

        backup_row = QHBoxLayout()
        backup_btn = QPushButton("Backup Database")
        backup_btn.clicked.connect(self._backup)
        restore_btn = QPushButton("Restore Database")
        restore_btn.clicked.connect(self._restore)
        backup_row.addWidget(backup_btn)
        backup_row.addWidget(restore_btn)
        backup_row.addStretch()
        root.addLayout(backup_row)

        users_lbl = QLabel("User Accounts")
        users_lbl.setStyleSheet("font-size: 16px; font-weight: 700; color: white; margin-top: 10px;")
        root.addWidget(users_lbl)

        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["Username", "Role", "Active"])
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        root.addWidget(self.table)

    def refresh(self):
        rows = self.db.query(
            """SELECT u.username, r.name as role, u.is_active FROM users u
               JOIN roles r ON r.id = u.role_id ORDER BY r.name, u.username LIMIT 300"""
        )
        self.table.setRowCount(len(rows))
        for r, row in enumerate(rows):
            self.table.setItem(r, 0, QTableWidgetItem(row["username"]))
            self.table.setItem(r, 1, QTableWidgetItem(row["role"]))
            self.table.setItem(r, 2, QTableWidgetItem("Yes" if row["is_active"] else "No"))

    def _backup(self):
        suggested = "supermarket_backup_{}.db".format(datetime.now().strftime("%Y%m%d_%H%M%S"))
        path, _ = QFileDialog.getSaveFileName(self, "Backup Database", suggested, "SQLite DB (*.db)")
        if path:
            shutil.copy(DATABASE_PATH, path)
            QMessageBox.information(self, "Backup complete", "Database backed up to:\n" + path)

    def _restore(self):
        path, _ = QFileDialog.getOpenFileName(self, "Restore Database", "", "SQLite DB (*.db)")
        if path:
            QMessageBox.warning(
                self, "Restart required",
                "The backup file was selected. Close the application, replace\n"
                "'{}' with the chosen backup, then relaunch.".format(DATABASE_PATH))
