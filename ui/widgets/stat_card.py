from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel, QHBoxLayout
from PySide6.QtCore import Qt
import qtawesome as qta


class StatCard(QFrame):
    def __init__(self, icon_name: str, title: str, value: str, color="#3f8cff", parent=None):
        super().__init__(parent)
        self.setObjectName("card")
        self.setMinimumHeight(110)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(18, 16, 18, 16)

        top = QHBoxLayout()
        icon_lbl = QLabel()
        icon_lbl.setPixmap(qta.icon(icon_name, color=color).pixmap(28, 28))
        top.addWidget(icon_lbl)
        top.addStretch()
        outer.addLayout(top)

        self.value_lbl = QLabel(value)
        self.value_lbl.setStyleSheet("font-size: 24px; font-weight: 700; color: white;")
        outer.addWidget(self.value_lbl)

        title_lbl = QLabel(title)
        title_lbl.setStyleSheet("color: #9aa0ac; font-size: 12px;")
        outer.addWidget(title_lbl)

    def set_value(self, value: str):
        self.value_lbl.setText(value)
