from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QFrame,
    QMessageBox, QStackedWidget
)
from PySide6.QtCore import Qt

from services.auth_service import AuthService


class LoginScreen(QWidget):
    """
    user_type: "customer" or "employee"
    on_success(user_dict, user_type) is called after a successful login.
    on_back() returns to the welcome screen.
    """

    def __init__(self, user_type: str, on_success, on_back):
        super().__init__()
        self.user_type = user_type
        self.on_success = on_success
        self.on_back = on_back
        self.auth = AuthService()
        self._build_ui()

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setAlignment(Qt.AlignCenter)
        root.setSpacing(16)

        card = QFrame()
        card.setObjectName("card")
        card.setFixedWidth(380)
        form = QVBoxLayout(card)
        form.setContentsMargins(30, 30, 30, 30)
        form.setSpacing(14)

        title = QLabel(("Customer" if self.user_type == "customer" else "Employee") + " Login")
        title.setStyleSheet("font-size: 20px; font-weight: 700; color: white;")
        title.setAlignment(Qt.AlignCenter)
        form.addWidget(title)

        self.username = QLineEdit()
        self.username.setPlaceholderText("Username")
        form.addWidget(self.username)

        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.Password)
        form.addWidget(self.password)

        login_btn = QPushButton("Login")
        login_btn.setStyleSheet(
            "background-color: #3f8cff; color: white; padding: 10px; "
            "border-radius: 8px; font-weight: 600;"
        )
        login_btn.clicked.connect(self._attempt_login)
        form.addWidget(login_btn)

        if self.user_type == "customer":
            signup_btn = QPushButton("New here? Create an account")
            signup_btn.setFlat(True)
            signup_btn.setStyleSheet("color: #3f8cff; border: none;")
            signup_btn.clicked.connect(self._open_signup)
            form.addWidget(signup_btn)
        else:
            hint = QLabel("Default admin -> Ibrahim Sherif / 1975")
            hint.setStyleSheet("color: #6d7280; font-size: 11px;")
            hint.setAlignment(Qt.AlignCenter)
            form.addWidget(hint)

        back_btn = QPushButton("<- Back")
        back_btn.setFlat(True)
        back_btn.setStyleSheet("color: #9aa0ac; border: none;")
        back_btn.clicked.connect(self.on_back)
        form.addWidget(back_btn)

        root.addWidget(card)

        self.signup_card = None

    def _attempt_login(self):
        u, p = self.username.text().strip(), self.password.text()
        if not u or not p:
            QMessageBox.warning(self, "Missing info", "Please enter both username and password.")
            return
        if self.user_type == "customer":
            user = self.auth.login_customer(u, p)
        else:
            user = self.auth.login_employee(u, p)
        if user:
            self.on_success(user, self.user_type)
        else:
            QMessageBox.critical(self, "Login failed", "Invalid username or password.")

    def _open_signup(self):
        from ui.signup_screen import SignupDialog
        dlg = SignupDialog(self.auth, self)
        if dlg.exec():
            self.username.setText(dlg.result_username)
            QMessageBox.information(self, "Account created",
                                     "Account created! You can now log in.")
