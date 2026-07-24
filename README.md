<div align="center">

<p align="center">
  <img src="assets/logo.png" alt="FreshMart Supermarket System Logo" width="39%">
</p>

# 🛒 FreshMart — Supermarket Management System

### A console-based supermarket simulation engineered on seven classic data structures & algorithms

*Linked Lists · Stacks · Queues · Binary Search · Merge Sort · Min-Heaps · Max-Heaps — working together in one coherent retail workflow.*

<br/>

[![Python Version](https://img.shields.io/badge/python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)](#-license)
[![Platform](https://img.shields.io/badge/platform-cross--platform-lightgrey?style=for-the-badge)](#)
[![Status](https://img.shields.io/badge/status-active-success?style=for-the-badge)](#)
[![Last Commit](https://img.shields.io/github/last-commit/your-username/freshmart-supermarket-system?style=for-the-badge)](#)
[![Stars](https://img.shields.io/github/stars/your-username/freshmart-supermarket-system?style=for-the-badge)](#)
[![Forks](https://img.shields.io/github/forks/your-username/freshmart-supermarket-system?style=for-the-badge)](#)
[![Issues](https://img.shields.io/github/issues/your-username/freshmart-supermarket-system?style=for-the-badge)](#)
[![Pull Requests](https://img.shields.io/github/issues-pr/your-username/freshmart-supermarket-system?style=for-the-badge)](#)
[![Contributions Welcome](https://img.shields.io/badge/contributions-welcome-orange.svg?style=for-the-badge)](#-contributing)

</div>

<br/>

> **Note:** Replace `your-username/freshmart-supermarket-system` in the badge URLs above with your actual GitHub `owner/repo` path once this project is pushed, so the badges render live data instead of placeholders.

---

## 📸 Project Preview

<div align="center">

| Main Menu | Products | Shopping Cart |
|:---:|:---:|:---:|
| ![Main Menu](assets/home.png) | ![Products](assets/products.png) | ![Shopping Cart](assets/cart.png) |

| Checkout | Cashier Queue | Product Search |
|:---:|:---:|:---:|
| ![Checkout](assets/checkout.png) | ![Cashier Queue](assets/cashier.png) | ![Product Search](assets/search.png) |

| Sales Report | Expiry Report |
|:---:|:---:|
| ![Sales Report](assets/reports.png) | ![Expiry Report](assets/expiry.png) |

</div>

> 📷 *Screenshots above are placeholders — drop your own terminal captures into the `assets/` folder using the same filenames to bring this section to life.*

---

## 📖 Table of Contents

- 🚀 [About The Project](#-about-the-project)
- ✨ [Key Features](#-key-features)
- 🛠️ [Built With](#-built-with)
- 📂 [Project Structure](#-project-structure)
- ⚙️ [Installation](#-installation)
- 💻 [Usage](#-usage)
- 🔄 [Application Workflow](#-application-workflow)
- 🖼️ [Screenshots](#-screenshots)
- 🚧 [Future Improvements](#-future-improvements)
- ⚡ [Performance](#-performance)
- 🔒 [Security](#-security)
- 🧹 [Code Quality](#-code-quality)
- 🤝 [Contributing](#-contributing)
- 📄 [License](#-license)
- 👨‍💻 [Author](#-author)
- ⭐ [Support](#-support)

---

## 🧭 About The Project

**FreshMart** is a fully interactive, terminal-based Supermarket Management System written in pure Python. It simulates the real operational flow of a small supermarket — from stocking products and building customer carts, all the way to routing shoppers into checkout queues and printing a paid receipt with change.

Unlike most beginner CLI projects, FreshMart wasn't built by picking whatever `list` or `dict` gets the job done fastest. It was deliberately engineered so that **every core operation is backed by the data structure best suited to it**:

- A shopping cart is a genuine **linked list**, not a Python list in disguise.
- Undo history is a real **stack**, driving a working command-reversal system.
- Cashier lines are real **FIFO queues**, with fairness enforced by lowest-ID-first processing.
- Product lookup is **binary search** over kept-sorted indexes — not a linear scan.
- Expiry sorting is a hand-written **merge sort**, not `list.sort()`.
- "Top sellers" and "nearest to expire" are backed by a **max-heap** and a **min-heap**, respectively.
- Even cashier load-balancing — *which register gets the next customer* — is decided by a min-heap of queue lengths.

**Why it was built:** to prove, with a believable end-to-end application rather than isolated toy examples, that classical data structures and algorithms aren't academic trivia — they're the right tool for real, everyday problems like "find this product fast" or "don't overload one cashier."

**Who it's for:**
- 🎓 Computer Science students studying **Data Structures & Algorithms**, looking for a reference implementation that goes beyond textbook pseudocode.
- 👨‍💻 Developers who want a clean, dependency-free example of composing multiple custom data structures inside one Python application.
- 🧑‍🏫 Instructors and reviewers evaluating a DSA course project with real, working, story-driven code.

**Main objective:** deliver a single, runnable, zero-dependency Python program that a user can operate end-to-end — add stock, shop, undo mistakes, search, sort, check out, get change — while transparently demonstrating correct, complexity-aware use of seven fundamental data structures.

---

## ✨ Key Features

<div align="center">

| Feature | Description | Data Structure / Algorithm |
|---|---|---|
| 🧾 **Product Management** | Add new products with barcode, name, price, stock, and expiry date; duplicate barcodes are automatically rejected. | Binary-search-backed catalog |
| 📦 **Inventory Viewing** | Browse the full product catalog in a clean, aligned console table, including live "near expiry" flags. | Array / List |
| 👤 **Customer Registration** | Register any number of simultaneous shoppers, each with an isolated cart and undo history. | Hash Map (`dict`) |
| 🛍️ **Shopping Cart** | Add or remove items with live stock validation and automatic quantity merging for repeat products. | **Linked List** |
| ↩️ **Undo Last Action** | Reverse the most recent cart action (add or remove) per customer, including partial-quantity removals. | **Stack (LIFO)** |
| 🔎 **Product Search** | Instantly locate a product by name or barcode. | **Binary Search — O(log n)** |
| 📅 **Sort by Expiry** | View the entire catalog ordered by soonest-to-expire, computed on demand. | **Merge Sort — O(n log n)** |
| 🏆 **Top-Selling Report** | Rank products by cumulative units sold, refreshed after every sale. | **Max-Heap** |
| ⏰ **Near-Expiry Report** | Instantly surface the products closest to spoiling. | **Min-Heap** |
| 🧮 **Auto Cashier Assignment** | Routes each customer to Fast (≤10 items) or Regular (>10 items) lane, then to whichever cashier currently has the shortest line. | **Min-Heap Load Balancing** |
| 🚶 **FIFO Checkout Processing** | Serves customers strictly in arrival order at each register. | **Queue (FIFO)** |
| 🧾 **Receipt Generation** | Prints an itemized receipt with subtotal per line and a grand total. | — |
| 💵 **Payment & Change Calculation** | Accepts cash input, validates sufficiency, and computes change automatically. | Input validation loop |
| 📊 **Live Cashier Status Board** | Displays every register's queue, customer order, and totals across both lanes. | Queue traversal |
| 🛡️ **Input Validation & Error Handling** | Guards every numeric/text entry point against empty, negative, or non-numeric input. | `try/except`, guard clauses |
| 🖥️ **Interactive Menu System** | A single, self-clearing menu loop dispatches all 14 features by number. | Dynamic dispatch (`getattr`) |

</div>

> ℹ️ **Honesty note:** this build is intentionally scoped to what's implemented — there is currently **no login/authentication system**, **no file or database persistence** (all state lives in memory for the duration of one run), and **no discount engine**. These are called out explicitly in [Future Improvements](#-future-improvements) rather than claimed here.

---

## 🛠️ Built With

<div align="center">

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)

</div>

This project is built with **pure Python** and the **standard library only** — no third-party packages, no `requirements.txt` needed:

| Module | Purpose |
|---|---|
| `heapq` | Powers the max-heap (top sellers), min-heap (nearest expiry), and the min-heap-based cashier load-balancing. |
| `os` | Clears the terminal screen cross-platform (`cls` on Windows, `clear` on Unix-like systems) between menu redraws. |
| `datetime` (`date`, `timedelta`) | Models real product expiry dates, computes days-remaining, and timestamps receipts. |

Zero external dependencies means the project runs on any machine with a standard Python 3 installation — nothing to `pip install`.

---

## 🗂️ Project Structure

The current codebase lives as a single, well-organized Python source file (originally authored inside a Jupyter Notebook cell), structured top-to-bottom as reusable blocks:

```
FreshMart-Supermarket-System/
│
├── supermarket.py           # Full application source (entry point at the bottom)
│   │
│   ├── Print Helpers          → divider(), header(), success(), error(), info(), warn(), clear()
│   ├── Product                → core data model for a catalog item
│   ├── CartNode / ShoppingCart→ Linked List implementation of the shopping cart
│   ├── Stack                  → generic LIFO used for undo history & bill reversal
│   ├── Customer                → bundles a cart + an undo stack per shopper
│   ├── CashierQueue            → FIFO queue for a single register
│   ├── CashierManager          → owns all registers + min-heap load balancing
│   ├── Inventory                → product catalog, binary search, merge sort
│   ├── TopSalesHeap             → max-heap for best-selling products
│   ├── ExpiryHeap                → min-heap for soonest-to-expire products
│   ├── SupermarketSystem         → top-level controller + interactive menu loop
│   └── if __name__ == "__main__" → application entry point
│
├── assets/                   # Screenshots used in this README (add your own)
│   ├── logo.png
│   ├── home.png
│   ├── products.png
│   ├── cart.png
│   ├── checkout.png
│   ├── cashier.png
│   ├── search.png
│   ├── reports.png
│   ├── expiry.png
│   └── workflow.png
│
├── LICENSE
└── README.md
```

> 🧩 **Suggested modularization:** for larger contributions, consider splitting `supermarket.py` into `models.py`, `cart.py`, `stack.py`, `queue_.py`, `inventory.py`, `heaps.py`, `customer.py`, and `system.py` — see [Future Improvements](#-future-improvements).

---

## ⚙️ Installation

FreshMart has **zero external dependencies**, so setup takes less than a minute.

### 1. Clone the repository

```bash
git clone https://github.com/your-username/freshmart-supermarket-system.git
cd freshmart-supermarket-system
```

### 2. Create a virtual environment *(optional, but recommended)*

```bash
python -m venv venv
```

### 3. Activate the environment

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 4. Install dependencies

```bash
# None required — the project uses only the Python standard library.
```

### 5. Run the project

```bash
python supermarket.py
```

> ✅ Requires **Python 3.9+**. No `pip install` step is necessary.

---

## 🚀 Usage

On launch, FreshMart automatically pre-loads 12 realistic demo products (Milk, Bread, Cheese, Eggs, and more) so you can start exploring immediately — no manual setup required.

```
==============================================================
    FreshMart Supermarket  -  Management System
==============================================================
  Customers shopping: None
--------------------------------------------------------------
  [ 1]  Add new product
  [ 2]  View all products
  [ 3]  Add new customer
  [ 4]  Add item(s) to cart
  [ 5]  Remove item(s) from cart
  [ 6]  View customer cart
  [ 7]  Undo last cart action       [Stack]
  [ 8]  Search product              [Binary Search]
  [ 9]  Sort products by expiry     [Merge Sort]
  [10]  Show top selling products   [Max-Heap]
  [11]  Show products near expiry   [Min-Heap]
  [12]  Checkout customer           [Auto-Assign + Payment]
  [13]  Process next in queue       [FIFO Cashier Processing]
  [14]  Cashier status              [Queue Display]
  [ 0]  Exit
--------------------------------------------------------------
```

### Example walkthrough

```text
Enter option: 3
  Customer name: Mona
  [OK] Customer 'Mona' has been added successfully.

Enter option: 4
  → Search "Milk 1L", quantity 1  → added to cart
  → Search "Bread Loaf", quantity 1 → added to cart

Enter option: 12
  → Mona has 2 items → routed to Fast Checkout, Cashier 1

Enter option: 13
  → Select lane [1] Fast Checkout
  → Prints itemized receipt, prompts for cash, prints change
  → "Thank you for shopping with us, Mona!"
```

Every menu option loops back to the main menu automatically, so a full shopping session — registration → cart building → checkout — takes just a handful of keystrokes.

---

## 🔄 Application Workflow

```
                     ┌─────────────────────┐
                     │   Program Starts     │
                     └──────────┬───────────┘
                                │
                     ┌──────────▼───────────┐
                     │  Load Demo Inventory  │
                     └──────────┬───────────┘
                                │
                     ┌──────────▼───────────┐
                     │     Display Menu      │◄──────────────┐
                     └──────────┬───────────┘                │
                                │                              │
                     ┌──────────▼───────────┐                │
                     │   Read User Choice    │                │
                     └──────────┬───────────┘                │
                                │                              │
                 ┌──────────────┼───────────────┐              │
                 │              │               │              │
        ┌────────▼───────┐  ┌───▼────────┐  ┌───▼────────┐    │
        │  Exit  (“0”)    │  │ Valid menu │  │  Invalid    │    │
        │                 │  │  option     │  │  input      │    │
        └────────┬────────┘  └───┬────────┘  └───┬────────┘    │
                 │               │                │              │
                 │      ┌────────▼────────┐        │              │
                 │      │  Dispatch to the  │        │              │
                 │      │  matching menu_*  │        │              │
                 │      │      method       │        │              │
                 │      └────────┬────────┘        │              │
                 │               │                │              │
                 │      ┌────────▼────────┐        │              │
                 │      │  Process data     │        │              │
                 │      │  (cart / search /  │       │              │
                 │      │  sort / checkout)  │       │              │
                 │      └────────┬────────┘        │              │
                 │               │                │              │
                 │      ┌────────▼────────┐        │              │
                 │      │  Print result to  │────────┴──────────────┘
                 │      │     console       │
                 │      └────────────────────┘
                 │
        ┌────────▼────────┐
        │   Program Ends    │
        └───────────────────┘
```

---

## 🖼️ Screenshots

<div align="center">

| Screen | Description | Preview |
|---|---|---|
| **Main Menu** | The central navigation hub, listing all 14 features alongside a live "customers shopping" status bar. | ![Main Menu](assets/home.png) |
| **Product Inventory** | The full product catalog, displayed as a clean, aligned console table with live near-expiry flags. | ![Products](assets/products.png) |
| **Shopping Cart** | A customer's active cart — linked-list-backed — showing per-item quantity, unit price, and running subtotal. | ![Shopping Cart](assets/cart.png) |
| **Checkout & Receipt** | The itemized receipt, cash payment prompt, and automatic change calculation at the point of sale. | ![Checkout](assets/checkout.png) |
| **Cashier Queue** | A live view of every register's FIFO line, split across Fast and Regular lanes with customer order numbers. | ![Cashier Queue](assets/cashier.png) |
| **Binary Search Results** | Instant product lookup by name or barcode, resolved in O(log n) against the sorted catalog index. | ![Product Search](assets/search.png) |
| **Top Selling Products Report** | The max-heap-powered leaderboard ranking products by cumulative units sold. | ![Sales Report](assets/reports.png) |
| **Near Expiry Products Report** | The min-heap-powered report surfacing which products are closest to spoiling. | ![Expiry Report](assets/expiry.png) |
| **Application Workflow** | Overall supermarket workflow showing how customers, inventory, carts, checkout, queues, and reports interact. | ![Application Workflow](assets/workflow.png) |

</div>

> Add screenshots to the `assets/` folder using the filenames above to populate this gallery.

---

## 🔮 Future Improvements

<details>
<summary><strong>Click to expand the roadmap</strong></summary>

<br/>

- [ ] 💾 **Persistence layer** — save/restore inventory and sales history via JSON or SQLite so data survives restarts.
- [ ] 🔐 **Authentication** — add a lightweight cashier/manager login and role-based menu access.
- [ ] 🏷️ **Discount engine** — support percentage or fixed-amount discount codes applied at checkout.
- [ ] ⚡ **O(1) queue operations** — swap the list-based `CashierQueue` for `collections.deque` to eliminate O(n) `dequeue()` calls.
- [ ] 🧱 **Modular package layout** — split the single source file into `models/`, `structures/`, and `system/` modules (see [Project Structure](#-project-structure)).
- [ ] ✅ **Automated test suite** — unit tests for the linked list, stack, queue, binary search, and merge sort implementations.
- [ ] 🧠 **Centralized validation** — move field checks (e.g. non-negative price) into model constructors so every creation path is protected.
- [ ] 📈 **Exportable sales reports** — CSV/PDF export of top-sellers and revenue summaries.
- [ ] 🖥️ **Optional GUI** — a Tkinter or PyQt front end reusing the same backend classes.

</details>

---

## 📊 Performance

Every core operation is implemented with an explicit, documented complexity target:

| Operation | Complexity | Structure |
|---|---|---|
| Add item to cart | O(n) | Linked List traversal |
| Remove item from cart | O(n) | Linked List traversal |
| Undo last action | O(1) pop + O(n) reversal | Stack |
| Enqueue to cashier | O(1) | Queue |
| Dequeue from cashier | O(n) | Queue (list-backed) |
| Product search (name / barcode) | **O(log n)** | Binary Search |
| Sort by expiry | **O(n log n)** | Merge Sort |
| Top-N best sellers | O(k log n) | Max-Heap |
| Nearest expiry (peek) | **O(1)** | Min-Heap |
| Assign customer to shortest queue | **O(log c)** | Min-Heap |

At the scale the project targets — a boutique inventory and a handful of concurrent shoppers — every operation completes effectively instantly; the complexity guarantees matter for demonstrating correct algorithmic reasoning and would continue to hold at much larger catalog sizes.

---

## 🛡️ Security

As a single-operator console simulation, FreshMart focuses its safeguards on **data integrity and crash prevention** rather than network or multi-user security:

**Implemented:**
- ✅ Numeric input is wrapped in `try/except` to prevent crashes on malformed entries (letters where a number is expected, etc.).
- ✅ Negative price/stock values are rejected at entry.
- ✅ Duplicate barcodes and duplicate customer names are detected and blocked.
- ✅ Quantity requests exceeding available stock are rejected before mutating the cart.
- ✅ Menu selections are range-checked before indexing into any list, preventing out-of-bounds errors.

**Not yet implemented (see [Future Improvements](#-future-improvements)):**
- ⚠️ No authentication — anyone with terminal access has full operator privileges.
- ⚠️ No persistence layer, so there is no data-at-rest to secure (and no audit trail either).

---

## 🧹 Code Quality

FreshMart follows a clear **separation of concerns**:

- **Presentation helpers** (`divider`, `header`, `success`, `error`, `info`, `warn`) are isolated from business logic, keeping console formatting consistent and centralized.
- **Model classes** (`Product`, `CartNode`) hold only data and light formatting — no menu or I/O logic.
- **Structure classes** (`ShoppingCart`, `Stack`, `CashierQueue`, `CashierManager`, `Inventory`, `TopSalesHeap`, `ExpiryHeap`) each encapsulate exactly one data structure's behavior and expose a clean, minimal public API.
- **`SupermarketSystem`** acts as the sole controller, owning all subsystems and translating user input into calls against them — no other class talks directly to `input()`/`print()` for business decisions.
- Every custom structure's docstring documents its **time complexity per operation**, keeping performance characteristics visible at the point of use rather than buried in comments.
- The design favors **composition over inheritance** throughout — every relationship in the codebase is a clean "has-a," not an "is-a."

---

## 🤝 Contributing

Contributions are what make the open-source community such an incredible place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1. **Fork** the repository
2. **Create your feature branch**
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **Commit your changes**
   ```bash
   git commit -m "Add: AmazingFeature"
   ```
4. **Push to the branch**
   ```bash
   git push origin feature/AmazingFeature
   ```
5. **Open a Pull Request**

Please keep pull requests focused and well-described. Bug reports and feature requests are welcome via [Issues](../../issues).

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Ibrahim Sherif**
*Machine Learning Engineer*

- GitHub: [@ibrahimsherif-eng](https://github.com/ibrahimsherif-eng)

Built as a graduation project for the **Design and Analysis of Algorithms**.

<div align="center">

⭐ If you found this project useful, consider giving it a star!

</div> 

---

<div align="center">

Made with ☕ and a genuine love for clean data structures.

**[⬆ Back to Top](#-freshmart--supermarket-management-system)**

</div>
