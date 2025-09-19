# BudgetWise 💰

**Personal finance snapshots, expense tracking, and derived profit/loss analytics built with Django.**

BudgetWise models real-world accounting behavior using user-created *financial snapshots* (balance + inventory values at points in time) and derives income/net results by comparing snapshots and aggregating expenses between them. The app is intentionally minimal in surface features but strong in *temporal financial logic*, server-side business rules, and audit-friendly data handling.

---

## Screenshots / Demo

Below are screenshots demonstrating the core flows:

![Dashboard — Snapshot summary and derived net income](readme-images/dashboard.png)
*Dashboard snapshot: shows recent snapshots, derived income/net, and top expenses.*

![Expenses grouped by month](readme-images/expenses_monthly.png)
*Expenses page: month-wise grouping with totals for quick auditing.*

---

## Features

- **Snapshot-based accrual-style income derivation**
  Users create `FinancialSnapshot` entries recording `cash`, `inventory_value`, and `total_balance`. The app compares snapshots to calculate:

  ```
  Income = (Current total_balance − Previous total_balance) + Expenses_between_snapshots
  Net = Income − Expenses_between_snapshots
  ```

  Supports backdated entries, out-of-order data, duplicates, and edge cases.

- **Server-side business logic**
  Centralized in view functions and `templatetags/custom_tags.py` for maintainable and testable logic.

- **Robust data models**
  - Custom `User` model with `full_name` and fallback handling.
  - `FinancialSnapshot` with enforced ordering.
  - `Expense` with categories and defensive validation.

- **UX and data integrity**
  - Month-wise expense aggregation.
  - Snapshot date validation to prevent duplicates.
  - Clear delete confirmations and admin customizations.

- **Mobile-responsive UI**
  Built with responsive CSS for clean usability on all devices.

---

## Repository Structure

> **Root**
- `manage.py` — Django project runner.
- `requirements.txt` — Python dependencies.
- `Dockerfile`, `docker-compose.yml` — optional containerized environment.
- `README.md` — this file.

> **budgetwise/** (main Django app)
- `models.py` — `User`, `Category`, `Expense`, `FinancialSnapshot`.
- `views/` — CRUD logic for snapshots, expenses, and authentication.
- `templates/budgetwise/` — dashboard, auth, expenses, snapshots templates.
- `static/budgetwise/style.css` — responsive styles.
- `templatetags/custom_tags.py` — template filters for derived metrics.

> **readme-images/**
- `dashboard.png`
- `expenses_monthly.png`

---

## Getting Started

**Local Development:**

```bash
git clone <repo-url>
cd BudgetWise
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser  # optional
python manage.py runserver
# Open http://127.0.0.1:8000/
```

**Docker:**

```bash
docker-compose up --build
# Open http://127.0.0.1:8000/
```

---

## Technical Highlights

- **Core logic:** Snapshot comparison and accrual-style derivations (`budgetwise/views/views.py` → `index()`).
- **Validation:** Snapshot/expense numeric and date checks.
- **Template helpers:** Custom template filters in `templatetags/custom_tags.py`.
- **Expense grouping:** Month-wise aggregation (`budgetwise/views/expense_views.py`).

---

## Future Improvements

- Unit tests for snapshot arithmetic and edge cases.
- CSV import/export for expenses and snapshots.
- Enhanced charting (Recharts / Chart.js) and automated reports.
- Hardened authentication flows (password rules, password reset, multi-user support).

---

© Jamil Ahmed — *BudgetWise* — September 2025
