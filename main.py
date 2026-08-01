"""
Supermarket Management System - entry point.

Flow:
  1. Ensure the SQLite database exists (auto-create schema + seed on first run).
  2. Show the "Choose User Type" welcome screen.
  3. Route to the Customer or Employee login screen.
  4. On success, open the role-aware main window (sidebar + pages).
"""
import sys
from PySide6.QtWidgets import QApplication, QMainWindow

from database.db_manager import DatabaseManager
from ui.styles import apply_theme
from ui.welcome_screen import WelcomeScreen
from ui.login_screen import LoginScreen
from ui.main_window import MainWindow


class AppShell(QMainWindow):
    """A single top-level window that swaps its central widget between
    the welcome screen, login screen, and the full main window."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Supermarket Management System")
        self.resize(1000, 700)
        self.show_welcome()

    def show_welcome(self):
        self.setCentralWidget(WelcomeScreen(self.show_login))
        self.resize(1000, 700)

    def show_login(self, user_type):
        self.setCentralWidget(LoginScreen(user_type, self.on_login_success, self.show_welcome))

    def on_login_success(self, user, user_type):
        main_window_widget = MainWindow(user, user_type, self.logout)
        self.setCentralWidget(main_window_widget)
        self.setWindowTitle("Supermarket Management System")
        self.resize(1280, 800)

    def logout(self):
        self.show_welcome()


def main():
    DatabaseManager.instance()  # creates + seeds the DB on first run

    app = QApplication(sys.argv)
    apply_theme(app)

    window = AppShell()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
