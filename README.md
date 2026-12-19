# Supermarket Management System

![Desktop](https://img.shields.io/badge/Desktop-PySide6-13795B) ![Database](https://img.shields.io/badge/Database-SQLite-245B86)

A Python desktop application for exploring both sides of a supermarket transaction. Customers can browse products, while employees use a role-aware workspace for inventory, checkout and reporting.

![Point of sale](images/pos.png)

## Run locally

Use a fresh Python environment on a machine with a graphical desktop.

```bash
python -m pip install -r requirements.txt
python main.py
```

On first launch, [DatabaseManager](database/db_manager.py) opens the local SQLite database, creates the [schema](database/schema.sql) and seeds sample data. Use a writable checkout. Changes persist between launches.

## Try one store workflow

1. Choose a user type on the [welcome screen](images/welcome.png). Use the customer view to inspect the [catalog](images/customer_browse.png).
2. Sign in as an authorized employee and inspect [product management](images/product_management.png). Note the stock level of a sample product.
3. Complete a sample sale in the POS and compare the product record with the [sales view](images/sales.png) and [reports](images/reports.png).

## Code guide

| Location | Responsibility |
| --- | --- |
| [main.py](main.py) | Switches between welcome, login and main windows |
| [ui](ui) | Screens, navigation and styling |
| [services](services) and [models](models) | Store operations and domain objects |
| [database](database) and [seed](seed) | SQLite persistence and initial demonstration data |
| [config](config) | Application defaults |

## Demo boundaries

Keep the app isolated and use fictional records. The project includes default administrator settings and a basic password hash. Before real use, replace shared defaults with first-run enrollment, adopt a dedicated password hashing library and test permissions across employee roles.

Ibrahim Sherif · [License](LICENSE)
