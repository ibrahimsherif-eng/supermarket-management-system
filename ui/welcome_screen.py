from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFrame
from PySide6.QtCore import Qt
import qtawesome as qta

from config.settings import APP_NAME


class WelcomeScreen(QWidget):
    """First screen of the application: 'Choose User Type'."""

    def __init__(self, on_choose):
        super().__init__()
        self.on_choose = on_choose
        self._build_ui()

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setAlignment(Qt.AlignCenter)
        root.setSpacing(30)

        title = QLabel(APP_NAME)
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 28px; font-weight: 800; color: white;")
        root.addWidget(title)

        subtitle = QLabel("Choose how you'd like to continue")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("font-size: 14px; color: #9aa0ac;")
        root.addWidget(subtitle)

        row = QHBoxLayout()
        row.setSpacing(24)
        row.addStretch()
        row.addWidget(self._choice_card("mdi.account", "Customer",
                                         "Browse products & place orders",
                                         lambda: self.on_choose("customer")))
        row.addWidget(self._choice_card("mdi.store", "Employee",
                                         "Manage the store (Admin, Manager, Cashier)",
                                         lambda: self.on_choose("employee")))
        row.addStretch()
        root.addLayout(row)

    def _choice_card(self, icon, title, subtitle, callback):
        card = QFrame()
        card.setObjectName("card")
        card.setFixedSize(260, 220)
        lay = QVBoxLayout(card)
        lay.setAlignment(Qt.AlignCenter)
        lay.setSpacing(14)

        icon_lbl = QLabel()
        icon_lbl.setPixmap(qta.icon(icon, color="#3f8cff").pixmap(56, 56))
        icon_lbl.setAlignment(Qt.AlignCenter)
        lay.addWidget(icon_lbl)

        t = QLabel(title)
        t.setAlignment(Qt.AlignCenter)
        t.setStyleSheet("font-size: 18px; font-weight: 700; color: white;")
        lay.addWidget(t)

        s = QLabel(subtitle)
        s.setAlignment(Qt.AlignCenter)
        s.setWordWrap(True)
        s.setStyleSheet("color: #9aa0ac; font-size: 12px;")
        lay.addWidget(s)

        btn = QPushButton("Continue")
        btn.setCursor(Qt.PointingHandCursor)
        btn.setStyleSheet(
            "QPushButton { background-color: #3f8cff; color: white; border-radius: 8px; "
            "padding: 8px 20px; font-weight: 600; } "
            "QPushButton:hover { background-color: #2f78e8; }"
        )
        btn.clicked.connect(callback)
        lay.addWidget(btn)
        return card
