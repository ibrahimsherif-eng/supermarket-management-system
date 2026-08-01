"""Dark theme setup (qt-material) + extra stylesheet used across widgets."""
from qt_material import apply_stylesheet

EXTRA = {
    "density_scale": "0",
    "font_family": "Segoe UI",
}

CARD_STYLE = """
QFrame#card {
    background-color: #2b2f3a;
    border-radius: 14px;
}
QFrame#card:hover {
    background-color: #323744;
}
"""

SIDEBAR_STYLE = """
QFrame#sidebar {
    background-color: #1b1e27;
}
QPushButton#navBtn {
    text-align: left;
    padding: 12px 18px;
    border: none;
    border-radius: 10px;
    color: #cfd3dc;
    font-size: 14px;
}
QPushButton#navBtn:hover {
    background-color: #2b2f3a;
}
QPushButton#navBtn:checked {
    background-color: #3f8cff;
    color: white;
    font-weight: 600;
}
QLabel#brand {
    color: white;
    font-size: 17px;
    font-weight: 700;
    padding: 18px;
}
"""

TABLE_STYLE = """
QTableWidget {
    background-color: #23262f;
    border-radius: 10px;
    gridline-color: #343945;
    selection-background-color: #3f8cff;
}
QHeaderView::section {
    background-color: #1b1e27;
    color: #cfd3dc;
    padding: 8px;
    border: none;
    font-weight: 600;
}
"""


def apply_theme(app):
    apply_stylesheet(app, theme="dark_teal.xml", extra=EXTRA)
    app.setStyleSheet(app.styleSheet() + CARD_STYLE + SIDEBAR_STYLE + TABLE_STYLE)
