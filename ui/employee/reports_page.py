from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QGridLayout
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

from services.report_service import ReportService


class ReportsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.reports = ReportService()
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        root.setSpacing(14)

        title = QLabel("Reports")
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: white;")
        root.addWidget(title)

        grid = QGridLayout()
        grid.setSpacing(16)
        self.fig_revenue = Figure(figsize=(4.5, 3), facecolor="#23262f")
        self.canvas_revenue = FigureCanvas(self.fig_revenue)
        grid.addWidget(self.canvas_revenue, 0, 0)

        self.fig_top = Figure(figsize=(4.5, 3), facecolor="#23262f")
        self.canvas_top = FigureCanvas(self.fig_top)
        grid.addWidget(self.canvas_top, 0, 1)

        self.fig_category = Figure(figsize=(4.5, 3), facecolor="#23262f")
        self.canvas_category = FigureCanvas(self.fig_category)
        grid.addWidget(self.canvas_category, 1, 0)

        self.fig_customers = Figure(figsize=(4.5, 3), facecolor="#23262f")
        self.canvas_customers = FigureCanvas(self.fig_customers)
        grid.addWidget(self.canvas_customers, 1, 1)

        root.addLayout(grid)

    def refresh(self):
        self._plot_revenue()
        self._plot_top_products()
        self._plot_category()
        self._plot_customers()

    def _style(self, ax):
        ax.set_facecolor("#23262f")
        ax.tick_params(colors="#9aa0ac", labelsize=7, rotation=30)
        for spine in ax.spines.values():
            spine.set_color("#343945")

    def _plot_revenue(self):
        rows = self.reports.monthly_revenue(12)
        self.fig_revenue.clear()
        ax = self.fig_revenue.add_subplot(111)
        if rows:
            ax.bar([r["m"] for r in rows], [r["total"] for r in rows], color="#3f8cff")
        ax.set_title("Monthly Revenue", color="white", fontsize=10)
        self._style(ax)
        self.fig_revenue.tight_layout()
        self.canvas_revenue.draw()

    def _plot_top_products(self):
        rows = self.reports.top_products(8)
        self.fig_top.clear()
        ax = self.fig_top.add_subplot(111)
        if rows:
            names = [r["name"][:12] for r in rows]
            ax.barh(names, [r["units"] for r in rows], color="#26c281")
            ax.invert_yaxis()
        ax.set_title("Best Selling Products", color="white", fontsize=10)
        self._style(ax)
        self.fig_top.tight_layout()
        self.canvas_top.draw()

    def _plot_category(self):
        rows = self.reports.category_breakdown()
        self.fig_category.clear()
        ax = self.fig_category.add_subplot(111)
        if rows:
            ax.pie([r["revenue"] for r in rows], labels=[r["category"] for r in rows],
                   textprops={"color": "white", "fontsize": 6})
        ax.set_title("Revenue by Category", color="white", fontsize=10)
        self.fig_category.tight_layout()
        self.canvas_category.draw()

    def _plot_customers(self):
        rows = self.reports.customer_stats()[:8]
        self.fig_customers.clear()
        ax = self.fig_customers.add_subplot(111)
        if rows:
            names = [r["full_name"][:12] for r in rows]
            ax.barh(names, [r["spent"] for r in rows], color="#ff9f43")
            ax.invert_yaxis()
        ax.set_title("Top Customers by Spend", color="white", fontsize=10)
        self._style(ax)
        self.fig_customers.tight_layout()
        self.canvas_customers.draw()
