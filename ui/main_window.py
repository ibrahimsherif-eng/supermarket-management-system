from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QFrame, QPushButton,
    QLabel, QStackedWidget, QButtonGroup
)
from PySide6.QtCore import Qt
import qtawesome as qta

from config.settings import APP_NAME


EMPLOYEE_NAV = [
    ("dashboard", "mdi.view-dashboard", "Dashboard"),
    ("products", "mdi.package-variant", "Products"),
    ("pos", "mdi.point-of-sale", "POS / Checkout"),
    ("orders", "mdi.receipt", "Orders"),
    ("customers", "mdi.account-group", "Customers"),
    ("employees", "mdi.badge-account", "Employees"),
    ("suppliers", "mdi.truck-delivery", "Suppliers"),
    ("reports", "mdi.chart-bar", "Reports"),
    ("settings", "mdi.cog", "Settings"),
]

CUSTOMER_NAV = [
    ("browse", "mdi.storefront", "Browse Products"),
    ("cart", "mdi.cart", "My Cart"),
    ("orders", "mdi.receipt", "Order History"),
    ("profile", "mdi.account", "Profile"),
]


class MainWindow(QWidget):
    def __init__(self, user: dict, user_type: str, on_logout):
        super().__init__()
        self.user = user
        self.user_type = user_type
        self.on_logout = on_logout

        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        root.addWidget(self._build_sidebar())

        self.stack = QStackedWidget()
        root.addWidget(self.stack, 1)

        self.pages = {}
        self._build_pages()
        self._select_nav(0)

    # ------------------------------------------------------------------
    def _build_sidebar(self):
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(230)
        lay = QVBoxLayout(sidebar)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(4)

        brand = QLabel("🛒 " + APP_NAME)
        brand.setObjectName("brand")
        brand.setWordWrap(True)
        lay.addWidget(brand)

        who = QLabel("  " + self._display_name() + "\n  " + self._role_label())
        who.setStyleSheet("color: #9aa0ac; font-size: 12px; padding: 0 18px 10px 18px;")
        lay.addWidget(who)

        self.nav_group = QButtonGroup(self)
        self.nav_group.setExclusive(True)
        nav_items = EMPLOYEE_NAV if self.user_type == "employee" else CUSTOMER_NAV
        self.nav_keys = [key for key, _, _ in nav_items]

        for i, (key, icon, label) in enumerate(nav_items):
            btn = QPushButton("   " + label)
            btn.setObjectName("navBtn")
            btn.setCheckable(True)
            btn.setIcon(qta.icon(icon, color="#cfd3dc"))
            btn.clicked.connect(lambda checked, idx=i: self._select_nav(idx))
            self.nav_group.addButton(btn, i)
            lay.addWidget(btn)

        lay.addStretch()

        logout_btn = QPushButton("   Logout")
        logout_btn.setObjectName("navBtn")
        logout_btn.setIcon(qta.icon("mdi.logout", color="#ff6b6b"))
        logout_btn.clicked.connect(self.on_logout)
        lay.addWidget(logout_btn)

        return sidebar

    def _display_name(self):
        return self.user.get("full_name", "User")

    def _role_label(self):
        if self.user_type == "employee":
            return self.user.get("position", "Employee")
        return "Customer"

    def _select_nav(self, idx):
        btn = self.nav_group.button(idx)
        if btn:
            btn.setChecked(True)
        self.stack.setCurrentIndex(idx)
        key = self.nav_keys[idx]
        page = self.pages.get(key)
        if page and hasattr(page, "refresh"):
            page.refresh()

    # ------------------------------------------------------------------
    def _build_pages(self):
        if self.user_type == "employee":
            from ui.employee.dashboard_page import DashboardPage
            from ui.employee.products_page import ProductsPage
            from ui.employee.pos_page import POSPage
            from ui.employee.orders_page import OrdersPage
            from ui.employee.customers_page import CustomersPage
            from ui.employee.employees_page import EmployeesPage
            from ui.employee.suppliers_page import SuppliersPage
            from ui.employee.reports_page import ReportsPage
            from ui.employee.settings_page import SettingsPage

            self._add_page("dashboard", DashboardPage())
            self._add_page("products", ProductsPage())
            self._add_page("pos", POSPage(employee=self.user))
            self._add_page("orders", OrdersPage())
            self._add_page("customers", CustomersPage())
            self._add_page("employees", EmployeesPage())
            self._add_page("suppliers", SuppliersPage())
            self._add_page("reports", ReportsPage())
            self._add_page("settings", SettingsPage())
        else:
            from ui.customer.browse_page import BrowsePage
            from ui.customer.cart_page import CartPage
            from ui.customer.orders_page import CustomerOrdersPage
            from ui.customer.profile_page import ProfilePage

            cart_page = CartPage(customer=self.user)
            browse_page = BrowsePage(customer=self.user, cart_page=cart_page)

            self._add_page("browse", browse_page)
            self._add_page("cart", cart_page)
            self._add_page("orders", CustomerOrdersPage(customer=self.user))
            self._add_page("profile", ProfilePage(customer=self.user))

    def _add_page(self, key, widget):
        self.pages[key] = widget
        self.stack.addWidget(widget)
