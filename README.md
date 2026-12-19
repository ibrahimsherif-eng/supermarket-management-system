# Supermarket Management System

A PySide6 desktop demonstration of supermarket inventory and checkout. Follow one sale from an in-memory cart through the order, payment and stock records in SQLite.

[Run locally](#run-locally) · [Try one store workflow](#try-one-store-workflow) · [Follow a sale through the system](#follow-a-sale-through-the-system) · [Code guide](#code-guide) · [Demo boundaries](#demo-boundaries)

```mermaid
flowchart LR
    A[Welcome] --> B[Customer login]
    A --> C[Employee login]
    B --> D[Browse and cart]
    C --> E[Role-aware workspace]
    E --> F[Point of sale]
    E --> G[Reports]
    D --> H[SQLite]
    F --> H
    G --> H
```

*User type determines the entry route. Both sides of the store share the same local database.*

## Run locally

Use a fresh Python environment on a machine with a graphical desktop. Run these commands from the repository root. The app creates demonstration data on first launch, so use a writable directory.

```bash
python -m pip install -r requirements.txt
python main.py
```

On first launch, [DatabaseManager](database/db_manager.py) opens the local SQLite database, creates the [schema](database/schema.sql) and seeds sample data. Changes persist between launches.

## Try one store workflow

1. Choose a user type on the [welcome screen](images/welcome.png). Use the customer view to inspect the catalog.
2. Sign in as an authorized employee and open product management. Note the stock level of a sample product.
3. Complete a sample sale in the POS and compare the product record with the sales view and reports.

## Follow a sale through the system

![Welcome screen with separate customer and employee entry points](images/welcome.png)

*The application shell routes each user type to a login screen and then opens a role-aware workspace.*

```mermaid
sequenceDiagram
    participant UI as Checkout screen
    participant Cart as CartSession
    participant Orders as OrderService
    participant DB as SQLite
    UI->>Cart: Add product and quantity
    Cart->>Cart: Store inverse operation
    UI->>Cart: Read line items
    UI->>Orders: Checkout with payment details
    Orders->>DB: Create order
    loop Each product
        Orders->>DB: Write line and sale
        Orders->>DB: Update stock and units sold
    end
    Orders->>DB: Record payment
    Orders-->>UI: Invoice number, totals and change
```

*Checkout writes several related records. The cart and its undo history live in memory before the order is placed.*

### Cart behavior

[CartSession](services/cart_service.py) wraps a linked-list shopping cart and a last-in, first-out stack implemented in [data_structures.py](models/data_structures.py). Adding a line pushes a remove operation. Removing a line saves enough information to add it back. Direct quantity edits do not push an undo entry, so test those separately.

### Check the arithmetic

The [order service](services/order_service.py) sums line subtotals, deducts the discount, then applies the configured 14% tax rate to the discounted amount. The following is a worked example with arbitrary amounts.

| Step | Calculation | Amount |
| --- | --- | ---: |
| Basket | 2 × 50.00 | 100.00 |
| Discount | 100.00 × 0.10 | 10.00 |
| Tax | 90.00 × 0.14 | 12.60 |
| Total | 90.00 + 12.60 | 102.60 |
| Change | 110.00 − 102.60 | 7.40 |

### Reconcile inventory

*Record the initial stock, buy two units and check whether the stock and sales columns reflect the change. Use fictional products and a disposable database.*

[ReportService](services/report_service.py) exposes daily sales, monthly revenue, top products, category totals and customer statistics. Compare the sale with the reporting period in use. Each database `execute` commits individually. Wrapping checkout in a single transaction would help prevent partial orders if a later write fails.

## Code guide

| Location | Responsibility |
| --- | --- |
| [main.py](main.py) | Switches between welcome, login and main windows |
| [ui](ui) | Screens, navigation and styling |
| [services](services) and [models](models) | Store operations and domain objects |
| [database](database) and [seed](seed) | SQLite persistence and initial demonstration data |
| [config](config) | Application defaults |

### Test the undo boundary

Add one item to an empty cart, undo the action and verify that the cart is empty. Next, add it again and edit its quantity. The quantity change has no separate undo entry. Test this behavior before using undo during a checkout demonstration.

## Demo boundaries

Keep the app isolated and use fictional records. The project includes default administrator settings and a basic password hash. Before real use, replace shared defaults with first-run enrollment, adopt a dedicated password hashing library and test permissions across employee roles.

Ibrahim Sherif · [License](LICENSE)
