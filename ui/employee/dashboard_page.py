from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QGridLayout, QTableWidget,
    QTableWidgetItem, QHeaderView
)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

from services.report_service import ReportService
from services.order_service import OrderService
from ui.widgets.stat_card import StatCard


class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()
        self.reports = ReportService()
        self.orders = OrderService()
        self._build_ui()

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        root.setSpacing(18)

        title = QLabel("Dashboard")
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: white;")
        root.addWidget(title)

        grid = QGridLayout()
        grid.setSpacing(14)
        self.cards = {}
        specs = [
            ("today_sales", "mdi.cash", "Today's Sales"),
            ("month_revenue", "mdi.chart-line", "Monthly Revenue"),
            ("products", "mdi.package-variant", "Products"),
            ("customers", "mdi.account-group", "Customers"),
            ("orders", "mdi.receipt", "Orders"),
            ("employees", "mdi.badge-account", "Employees"),
            ("low_stock", "mdi.alert", "Low Stock Items"),
        ]
        for i, (key, icon, label) in enumerate(specs):
            card = StatCard(icon, label, "0")
            self.cards[key] = card
            grid.addWidget(card, i // 4, i % 4)
        root.addLayout(grid)

        mid = QHBoxLayout()
        mid.setSpacing(16)

        self.figure = Figure(figsize=(5, 3), facecolor="#23262f")
        self.canvas = FigureCanvas(self.figure)
        mid.addWidget(self.canvas, 2)

        self.recent_table = QTableWidget(0, 4)
        self.recent_table.setHorizontalHeaderLabels(["Invoice", "Customer", "Date", "Total"])
        self.recent_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.recent_table.verticalHeader().setVisible(False)
        mid.addWidget(self.recent_table, 3)

        root.addLayout(mid, 1)

    def refresh(self):
        stats = self.reports.dashboard_stats()
        self.cards["today_sales"].set_value("EGP {:.2f}".format(stats["today_sales"]))
        self.cards["month_revenue"].set_value("EGP {:.2f}".format(stats["month_revenue"]))
        self.cards["products"].set_value(str(stats["products"]))
        self.cards["customers"].set_value(str(stats["customers"]))
        self.cards["orders"].set_value(str(stats["orders"]))
        self.cards["employees"].set_value(str(stats["employees"]))
        self.cards["low_stock"].set_value(str(stats["low_stock"]))

        self._draw_chart()
        self._fill_recent_orders()

    def _draw_chart(self):
        rows = self.reports.sales_last_n_days(14)
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.set_facecolor("#23262f")
        if rows:
            dates = [r["d"] for r in rows]
            totals = [r["total"] for r in rows]
            ax.plot(dates, totals, color="#3f8cff", marker="o")
            ax.fill_between(range(len(dates)), totals, color="#3f8cff", alpha=0.15)
        ax.set_title("Sales - last 14 days", color="white", fontsize=10)
        ax.tick_params(colors="#9aa0ac", labelsize=7, rotation=45)
        for spine in ax.spines.values():
            spine.set_color("#343945")
        self.figure.tight_layout()
        self.canvas.draw()

    def _fill_recent_orders(self):
        rows = self.orders.recent_orders(15)
        self.recent_table.setRowCount(len(rows))
        for r, row in enumerate(rows):
            self.recent_table.setItem(r, 0, QTableWidgetItem(row["invoice_no"]))
            self.recent_table.setItem(r, 1, QTableWidgetItem(row["customer_name"] or "Walk-in"))
            self.recent_table.setItem(r, 2, QTableWidgetItem(str(row["order_date"])[:16]))
            self.recent_table.setItem(r, 3, QTableWidgetItem("EGP {:.2f}".format(row["total"])))
