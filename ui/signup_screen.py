from PySide6.QtWidgets import QDialog, QVBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox


class SignupDialog(QDialog):
    def __init__(self, auth_service, parent=None):
        super().__init__(parent)
        self.auth = auth_service
        self.result_username = None
        self.setWindowTitle("Create Customer Account")
        self.setFixedWidth(340)

        lay = QVBoxLayout(self)
        self.full_name = QLineEdit(); self.full_name.setPlaceholderText("Full name")
        self.username = QLineEdit(); self.username.setPlaceholderText("Username")
        self.password = QLineEdit(); self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.Password)
        self.phone = QLineEdit(); self.phone.setPlaceholderText("Phone")
        self.email = QLineEdit(); self.email.setPlaceholderText("Email")
        self.address = QLineEdit(); self.address.setPlaceholderText("Address")

        for w in [self.full_name, self.username, self.password, self.phone,
                  self.email, self.address]:
            lay.addWidget(w)

        submit = QPushButton("Create account")
        submit.clicked.connect(self._submit)
        lay.addWidget(submit)

    def _submit(self):
        if not self.full_name.text() or not self.username.text() or not self.password.text():
            QMessageBox.warning(self, "Missing info", "Full name, username and password are required.")
            return
        customer, err = self.auth.register_customer(
            self.username.text().strip(), self.password.text(),
            self.full_name.text().strip(), self.phone.text().strip(),
            self.email.text().strip(), self.address.text().strip(),
        )
        if err:
            QMessageBox.critical(self, "Error", err)
            return
        self.result_username = self.username.text().strip()
        self.accept()
