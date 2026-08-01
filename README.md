<div align="center">

# 🛒 Supermarket Management System

### A modern, role-aware desktop POS & inventory platform built with PySide6

*From data structures coursework to a production-style commercial desktop application.*

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PySide6](https://img.shields.io/badge/PySide6-Qt%20for%20Python-41CD52?style=for-the-badge&logo=qt&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Charts-11557C?style=for-the-badge&logo=python&logoColor=white)
![Stars](https://img.shields.io/github/stars/your-username/your-repo?style=for-the-badge)
![Forks](https://img.shields.io/github/forks/your-username/your-repo?style=for-the-badge)
![Last Commit](https://img.shields.io/github/last-commit/your-username/your-repo?style=for-the-badge)

</div>

---

## 📑 Table of Contents

- 🧭 [Overview](#-overview)
- 🔄 [Application Workflow](#-application-workflow)
- 🚪 [Welcome Screen](#-welcome-screen)
- 🔐 [Authentication](#-authentication)
- 📊 [Dashboard](#-dashboard)
- 📦 [Product Management](#-product-management)
- 📉 [Inventory Management](#-inventory-management)
- 💳 [Point of Sale (POS)](#-point-of-sale-pos)
- 🧾 [Orders](#-orders)
- 📈 [Reports](#-reports)
- 👥 [Customers](#-customers)
- 🪪 [Employees](#-employees)
- 🚚 [Suppliers](#-suppliers)
- ⚙️ [Settings](#-settings)
- 🛍️ [Customer Storefront](#-customer-storefront)
- 🧠 [Algorithms & Data Structures](#-algorithms--data-structures)
- 🏛️ [Architecture](#-architecture)
- 🧰 [Tech Stack](#-tech-stack)
- 📁 [Project Structure](#-project-structure)
- ⚙️ [Installation](#-installation)
- 🖥️ [Usage](#-usage)
- 🗃️ [Database Design](#-database-design)
- 🚀 [Future Improvements](#-future-improvements)
- 📄 [License](#-license)
- 👨‍💻 [Author](#-author)
  
  ---

## 🧭 Overview

**Supermarket Management System** is a desktop application built with **PySide6 (Qt for Python)** and **SQLite** that simulates a real, commercial-grade supermarket: a point-of-sale checkout, product/inventory management, customer self-service ordering, and analytics reporting — all in one clean, dark-themed interface.

The project started as a **Data Structures course assignment** (a CLI program built around a singly linked list, a stack, binary search, merge sort, and heaps) and was rebuilt into a full **role-based desktop application** on top of that same algorithmic core: the linked-list shopping cart, the LIFO undo stack, binary search, merge sort, and heap-based analytics are still the exact structures doing the work — just now wired to a real database and a graphical interface instead of a terminal.

The app supports **two independent user journeys**:

- **Employees** (Admin / Manager / Cashier) get a full back-office dashboard: product catalog, point-of-sale checkout, order history, customer/employee/supplier directories, and visual reports.
- **Customers** get a self-service storefront: browse products, manage a cart, place orders, and view order history.

On first launch, the app automatically creates its SQLite database, seeds it with realistic demo data (products, customers, employees, suppliers, and thousands of historical orders), and provisions a default administrator account — so it's ready to explore in seconds.

---

## 🔄 Application Workflow

```
 Launch App
     │
     ▼
 Choose User Type ──────────────┐
     │                          │
     ▼                          ▼
 Customer Login/Signup      Employee Login
     │                          │
     ▼                          ▼
 Browse Products           Role-based Dashboard
     │                          │
     ▼                          ▼
 Add to Cart (Undo Stack)   Products / Inventory
     │                          │
     ▼                          ▼
 Place Order  ◄──── shared ────►  POS Checkout (Cart → Discount → Tax → Payment → Receipt)
     │                          │
     ▼                          ▼
 Order History              Orders / Reports / Settings
```

Every checkout — whether from the customer storefront or the employee POS screen — flows through the same `OrderService`: it records the order and its line items, deducts stock, logs the sale, and stores the payment, keeping both journeys consistent with a single source of truth.

The sections below walk through the application exactly as a user would experience it, screen by screen.

---

## 🚪 Welcome Screen

The first screen a user sees never assumes a role. Instead, it asks **"Choose User Type"** — Customer or Employee — and routes to a completely independent login flow for each. This keeps the customer-facing storefront and the internal management system cleanly separated from the very first click.

![Welcome](images/welcome.png)

---

## 🔐 Authentication

Both journeys start with a dedicated login screen (`ui/login_screen.py`):

- **Employee login** authenticates against the `users` → `employees` tables and grants access to the full back-office dashboard.
- **Customer login** authenticates against the `users` → `customers` tables and grants access to the self-service storefront.
- Passwords are never stored in plain text — they're hashed with **SHA-256** (`database/db_manager.hash_password`) before being written to or compared against the database.
- New customers can self-register through a **sign-up dialog** (`ui/signup_screen.py`), which validates required fields and rejects usernames that are already taken.
- A default **administrator account** is automatically provisioned the first time the database is created, so the app is usable immediately after installation.

![Login](images/login.png)

---

## 📊 Dashboard

The employee dashboard (`ui/employee/dashboard_page.py`) is the landing page after an employee logs in, giving an at-a-glance view of the whole store:

- **KPI cards**: today's sales, monthly revenue, active product count, customer count, order count, employee count, and low-stock item count — all queried live from the database via `ReportService`.
- **Statistics chart**: a 14-day sales trend rendered with Matplotlib.
- **Quick visibility into recent activity**: a table of the 15 most recent orders with invoice number, customer, date, and total.
- **Navigation**: the role-aware sidebar (shared by every employee page) provides one-click access to Products, POS, Orders, Customers, Employees, Suppliers, Reports, and Settings.

![Dashboard](images/dashboard.png)

---

## 📦 Product Management

The Products page (`ui/employee/products_page.py`) is where the catalog is maintained:

- **Add Product** — a dialog captures barcode, name, category, price, stock, reorder level, and expiry date.
- **Edit Product** — the same dialog pre-filled with the selected product's data.
- **Delete Product** — a confirmation-guarded **soft delete** (`is_active = 0`) that keeps historical orders intact instead of breaking referential integrity.
- **Search** — matches by product name or barcode using a **binary search** over the catalog pre-sorted by name, falling back to a substring match if there's no exact hit.
- **Categories** — every product is linked to a category (`categories` table), seeded with realistic grocery categories (Dairy, Bakery, Beverages, etc.).
- **Sorting views** — alphabetical, expiry date (merge sort), top-selling (max-heap), near-expiry (min-heap), and low-stock.
- **Validation** — a live `OK` / `Low stock` status column driven by each product's configured reorder level.

![Product Management](images/product_management.png)

---

## 📉 Inventory Management

Inventory isn't a separate screen in this project — stock control is built directly into the Product Management page and its underlying `ProductService`:

- **Stock quantities** are tracked per product and automatically decremented on every completed sale (POS or customer checkout).
- **Low stock** items are surfaced through a dedicated filter (`stock <= reorder_level`) and flagged with a red **"Low stock"** status in the table.
- **Stock updates** happen transactionally as part of checkout — every line item in an order reduces the corresponding product's stock and increments its sales counter.
- **Expiry tracking**: every product carries an expiry date, sortable via merge sort and queryable through the near-expiry min-heap view for proactive restocking.

*(Shown on the same screen as Product Management above — there is currently no dedicated Inventory screen; see [Future Improvements](#-future-improvements).)*

![Product Management](images/product_management.png)

---

## 💳 Point of Sale (POS)

The POS screen (`ui/employee/pos_page.py`) is a complete in-store checkout workflow:

- **Product selection** — search by barcode or name; matching results populate a table with an "Add" action per row, and out-of-stock products are blocked from being added.
- **Cart** — built on the original **linked-list `ShoppingCart`**; adding an already-present product increments its quantity instead of duplicating the row.
- **Quantity editing** — quantities accumulate as items are re-added; individual lines can be removed outright.
- **Undo** — a LIFO **`Stack`** records every add/remove so the last cart action can be reversed with one click.
- **Discounts** — a configurable discount percentage is applied to the subtotal before tax.
- **Tax** — a fixed **14% VAT** is calculated automatically on the discounted subtotal.
- **Payment** — a payment method selector (cash / card / wallet) and an editable "amount paid" field that computes change due.
- **Receipt generation** — checkout produces an itemized, on-screen text receipt showing the invoice number, line items, subtotal, discount, tax, total, and change.

![POS](images/pos.png)

---

## 🧾 Orders

The Orders page (`ui/employee/orders_page.py`) lists every completed transaction — invoice number, customer, employee, date, status, and total — sourced from the same `orders` table populated by both the POS screen and the customer storefront checkout.

![Sales](images/sales.png)

---

## 📈 Reports

The Reports page (`ui/employee/reports_page.py`) provides four Matplotlib visualizations pulled live from `ReportService`:

- **Monthly revenue** — a bar chart of the last 12 months.
- **Best-selling products** — a horizontal bar chart of top units sold.
- **Revenue by category** — a pie chart breakdown across product categories.
- **Top customers by spend** — a horizontal bar chart ranking customers by total spend.

![Reports](images/reports.png)

---

## 👥 Customers

The Customers page (`ui/employee/customers_page.py`) is a searchable directory of every registered customer, showing name, phone, email, loyalty points, and join date — filterable by name as you type.

![Customers](images/customers.png)

---

## 🪪 Employees

The Employees page (`ui/employee/employees_page.py`) lists every staff member with their position, phone, email, and hire date, giving managers a quick roster view.

![Employees](images/employees.png)

---

## 🚚 Suppliers

The Suppliers page (`ui/employee/suppliers_page.py`) lists every supplier on file — company name, contact person, phone, and email — for quick reference when restocking.

![Suppliers](images/suppliers.png)

---

## ⚙️ Settings

The Settings page (`ui/employee/settings_page.py`) covers store-level administration:

- **Backup** — exports the live SQLite database to a chosen `.db` file.
- **Restore** — guided restore: select a backup file, then follow the on-screen instructions to replace the active database file and restart the app.
- **User accounts** — a read-only table of every user, their role, and active status.

![Settings](images/settings.png)

---

## 🛍️ Customer Storefront

Customers get their own dedicated experience, entirely separate from the employee dashboard:

- **Browse** (`ui/customer/browse_page.py`) — search and filter the catalog by category.
- **Cart** (`ui/customer/cart_page.py`) — the same linked-list `ShoppingCart` and undo `Stack` used by the POS screen, adapted for self-service checkout with automatic 14% tax.
- **Order History** (`ui/customer/orders_page.py`) — every past order placed by the logged-in customer.
- **Profile** (`ui/customer/profile_page.py`) — the customer's own contact details and loyalty points.

![Customer Storefront](images/customer_browse.png)

---

## 🧠 Algorithms & Data Structures

This project's roots are a Data Structures course assignment, and those original structures are still exactly what powers the application today — they weren't replaced, just connected to a real UI and database. All of them live in [`models/data_structures.py`](models/data_structures.py).

| Structure / Algorithm | Where it's used | Time Complexity |
|---|---|---|
| **Linked List** (`CartNode` / `ShoppingCart`) | Backs every shopping cart in the app — both the employee **POS cart** and the customer **storefront cart** (`services/cart_service.py`) | `add_item` / `remove_item`: **O(n)** · `total_price` / `item_count`: **O(n)** |
| **Stack** (LIFO) | Undoes the last cart action (add/remove) on both the POS screen and the customer cart page | `push` / `pop` / `peek`: **O(1)** |
| **Binary Search** (`binary_search_by_name`) | Exact-match product lookup by name during catalog search (`ProductService.search`), over a list pre-sorted by name | **O(log n)** search on an **O(n log n)** pre-sort |
| **Merge Sort** (`merge_sort_by_expiry`) | Sorts the product catalog by expiry date for the "Expiry date" view on the Products page | **O(n log n)**, stable |
| **Max-Heap** (`heapq.nlargest` in `top_selling`) | Powers the "Top selling (Max-Heap)" product view and the dashboard's best-selling-products chart | **O(n + k log n)** for the top *k* items |
| **Min-Heap** (`heapq.nsmallest` in `nearest_expiry`) | Powers the "Near expiry (Min-Heap)" product view, surfacing stock closest to its expiry date | **O(n + k log n)** for the closest *k* items |

> Where *n* is the number of products and *k* is the number of results requested (e.g. top 10).
>
> This project does not currently implement a Queue or a custom Hash Table — Python's built-in `dict` (a hash table under the hood) is used for simple lookups, but there's no bespoke hash-table or queue implementation in the codebase.

---

## 🏛 Architecture

The application follows a simple, strict **layered architecture** — the UI never talks to the database directly, and the original coursework algorithms are isolated in their own layer so they can be reused by any service.

```mermaid
flowchart LR
    subgraph UI["🎨 ui/ — Presentation"]
        Welcome[Welcome Screen]
        Login[Login / Signup]
        MainWindow[Main Window & Sidebar]
        EmployeePages[Employee Pages]
        CustomerPages[Customer Pages]
    end

    subgraph Services["⚙️ services/ — Business Logic"]
        Auth[AuthService]
        ProductSvc[ProductService]
        CartSvc[CartSession]
        OrderSvc[OrderService]
        ReportSvc[ReportService]
    end

    subgraph Models["🧠 models/ — Algorithms"]
        DS[data_structures.py<br/>Linked List · Stack · Binary Search · Merge Sort · Heaps]
    end

    subgraph DB["🗄️ database/ — Persistence"]
        DBManager[DatabaseManager]
    end

    SQLite[("SQLite<br/>supermarket.db")]

    UI --> Services
    Services --> Models
    Services --> DB
    DB --> SQLite
```

- **`ui/`** — PySide6 widgets and pages only. No SQL, no business rules — pages call into `services/` and render what comes back. `MainWindow` is a single, role-aware shell that swaps its sidebar and page set based on whether a Customer or Employee logged in.
- **`services/`** — All business logic: authentication, checkout math (discount → tax → total), stock deduction, and report aggregation. Services are what the UI depends on.
- **`models/`** — The algorithmic core described above. Services use these structures (e.g. `OrderService`/`CartSession` operate on a `ShoppingCart` linked list) instead of plain lists or dicts.
- **`database/`** — `DatabaseManager` owns the single SQLite connection, schema bootstrap, and default-admin provisioning. Every service goes through it — nothing else touches `sqlite3` directly.
- **`config/`** — Centralized constants (paths, tax rate, seed volumes) consumed across every layer.

This separation means, for example, that the POS checkout screen and the customer checkout screen both call the exact same `OrderService.checkout()` — the business logic only exists in one place.

---

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| **Python 3** | Core application language |
| **PySide6 (Qt for Python)** | Desktop GUI framework |
| **SQLite** (`sqlite3`) | Embedded relational database |
| **qt-material** | Dark theme styling |
| **QtAwesome** | Icon set for sidebar/UI |
| **Matplotlib** | Dashboard and report charts |
| **Faker** | Realistic demo data generation |

---

## 📁 Project Structure

```
supermarket_system/
├── main.py                     # Application entry point
├── requirements.txt
├── config/
│   └── settings.py             # Paths, seed volumes, tax rate, defaults
├── database/
│   ├── db_manager.py           # Connection, schema bootstrap, default admin
│   └── schema.sql              # Full normalized schema (16 tables)
├── seed/
│   └── seeder.py                # Faker-based realistic data generator
├── models/
│   └── data_structures.py       # Linked-list cart, Stack, binary search, merge sort, heaps
├── services/
│   ├── auth_service.py
│   ├── product_service.py
│   ├── cart_service.py
│   ├── order_service.py
│   └── report_service.py
├── ui/
│   ├── styles.py                # Theme + shared stylesheets
│   ├── welcome_screen.py        # "Choose User Type" screen
│   ├── login_screen.py
│   ├── signup_screen.py
│   ├── main_window.py           # Sidebar shell + role-based page routing
│   ├── widgets/
│   │   └── stat_card.py
│   ├── employee/                # Dashboard, Products, POS, Orders, Customers,
│   │                             # Employees, Suppliers, Reports, Settings
│   └── customer/                # Browse, Cart, Orders, Profile
└── images/                      # README screenshots
```

---

## ⚙️ Installation

```bash
# 1. Clone the repository
git clone https://github.com/your-username/your-repo.git
cd your-repo/supermarket_system

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
python main.py
```

On first run, the app automatically creates `supermarket.db`, seeds it with demo data, and provisions the default admin account. This may take a few seconds — subsequent launches are instant.

---

## 🖥️ Usage

**Default administrator login:**

| Username | Password |
|---|---|
| `Ibrahim Sherif` | `1975` |

- Choose **Employee** on the welcome screen and log in with the credentials above to reach the full back-office dashboard (products, POS, reports, settings, etc.).
- Choose **Customer** to sign up for a new account, or log in with any seeded customer using the demo password `password123`, to browse products, manage a cart, and place orders.

---

## 🗃️ Database Design

The database is a normalized SQLite schema of **16 tables**, created automatically from `database/schema.sql`:

`roles`, `users`, `employees`, `customers`, `categories`, `suppliers`, `products`, `inventory_logs`, `shopping_cart`, `orders`, `order_items`, `sales`, `payments`, `reviews`, `settings`, `activity_logs`.

Key relationships:
- `users` holds credentials and links to either an `employees` or `customers` profile via `role_id`
- `products` reference a `category` and a `supplier`
- `orders` link to a `customer` and/or the `employee` who processed it, with related rows in `order_items`, `sales`, and `payments`
- Foreign keys are enforced (`PRAGMA foreign_keys = ON`), and indexes are defined on the most frequently queried columns (barcode, product name, customer/order lookups)

---

## 🚀 Future Improvements

- [ ] Dedicated Category and Inventory management screens (separate from Products)
- [ ] Physical receipt/thermal printer integration
- [ ] Live in-app database restore without requiring a manual restart
- [ ] Full CRUD for Employees and Suppliers (currently searchable directories)
- [ ] Barcode scanner hardware integration
- [ ] Product image uploads and gallery view
- [ ] Role-based permissions beyond Admin/Manager/Cashier (e.g. per-screen access control)
- [ ] Automated test suite (unit tests for services, UI tests for critical flows)

---

## 📄 License

This repository does not yet include a `LICENSE` file. Add one (e.g. the MIT License) before treating this project as open source, so others know how they're permitted to use it.

---

<div align="center">

# Ibrahim Sherif

### Machine Learning Engineer

<a href="https://github.com/ibrahimsherif-eng">
<img src="https://img.shields.io/badge/GitHub-@ibrahimsherif--eng-181717?style=for-the-badge&logo=github">
</a>

<img src="https://img.shields.io/badge/Machine%20Learning-Project-orange?style=for-the-badge">

🎓 University Project • Design and Analysis of Algorithms Course

⭐ If you enjoyed this project, leave a Star!

</div>

---
