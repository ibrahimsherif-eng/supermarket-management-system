from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame


class ProfilePage(QWidget):
    def __init__(self, customer: dict):
        super().__init__()
        self.customer = customer
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        root.setSpacing(10)

        title = QLabel("My Profile")
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: white;")
        root.addWidget(title)

        card = QFrame()
        card.setObjectName("card")
        lay = QVBoxLayout(card)
        lay.setContentsMargins(20, 20, 20, 20)
        fields = [
            ("Full name", customer.get("full_name")),
            ("Phone", customer.get("phone") or "-"),
            ("Email", customer.get("email") or "-"),
            ("Address", customer.get("address") or "-"),
            ("Loyalty points", str(customer.get("loyalty_points", 0))),
            ("Joined", str(customer.get("joined_at", ""))[:10]),
        ]
        for label, value in fields:
            row = QLabel("{}:  {}".format(label, value))
            row.setStyleSheet("color: #cfd3dc; font-size: 14px; padding: 4px 0;")
            lay.addWidget(row)
        root.addWidget(card)

    def refresh(self):
        pass
