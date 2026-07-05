        #!/usr/bin/env python3
"""
Demo seed script for HeadHouse.

Creates two demo users with 3 years of randomised budgets and expenses.
Safe to run multiple times — existing demo data is wiped before re-seeding.

Usage:
    python seed.py

Demo accounts created:
    demo1@demo.com  /  demo1pass   (higher budget profile)
    demo2@demo.com  /  demo2pass   (modest budget profile)
"""

import random
import uuid
from dataclasses import asdict

from passlib.hash import pbkdf2_sha256

from headhouse_library import create_app
from headhouse_library.models import Budget, Expense, User

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

YEARS = [2023, 2024, 2025]

DEMO_USERS = [
    {
        "email": "demo1@demo.com",
        "password": "demo1pass",
        "budget_range": (4000, 6000),
        "expense_count_range": (8, 15),
    },
    {
        "email": "demo2@demo.com",
        "password": "demo2pass",
        "budget_range": (2000, 3500),
        "expense_count_range": (5, 10),
    },
]

# (min_amount, max_amount, sample_titles)
EXPENSE_TYPES: dict[str, tuple[float, float, list[str]]] = {
    "Food": (
        30, 550,
        ["Groceries", "Restaurant", "Fast food", "Coffee shop", "Food delivery"],
    ),
    "Loans": (
        200, 900,
        ["Car loan", "Student loan", "Personal loan"],
    ),
    "Housing/Rent expenses": (
        400, 1600,
        ["Rent", "Electricity", "Water bill", "Gas bill", "Home insurance"],
    ),
    "Media and communication": (
        15, 120,
        ["Internet", "Phone bill", "Netflix", "Spotify", "Cable TV"],
    ),
    "Travel and vacations": (
        80, 1400,
        ["Flight tickets", "Hotel", "Airbnb", "Train ticket", "Car rental"],
    ),
    "Donations and gifts": (
        25, 300,
        ["Birthday gift", "Charity donation", "Wedding gift", "Christmas gifts"],
    ),
    "Entertainment and hobbies": (
        20, 350,
        ["Cinema", "Concert", "Books", "Gym membership", "Video games"],
    ),
    "Shopping": (
        40, 500,
        ["Clothing", "Shoes", "Electronics", "Furniture", "Accessories"],
    ),
    "Other": (
        10, 180,
        ["Haircut", "Pharmacy", "Parking", "Laundry", "Miscellaneous"],
    ),
}

# Weighted probability for picking an expense category
_TYPE_KEYS = list(EXPENSE_TYPES.keys())
_TYPE_WEIGHTS = [25, 10, 20, 10, 8, 5, 8, 9, 5]


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _make_expenses(date_str: str, count: int) -> list[Expense]:
    expenses = []
    for _ in range(count):
        exp_type = random.choices(_TYPE_KEYS, weights=_TYPE_WEIGHTS, k=1)[0]
        min_amt, max_amt, titles = EXPENSE_TYPES[exp_type]
        expenses.append(
            Expense(
                _id=uuid.uuid4().hex,
                title=random.choice(titles),
                type=exp_type,
                amount=round(random.uniform(min_amt, max_amt), 2),
                date=date_str,
            )
        )
    return expenses


def _seed_user(db, config: dict) -> None:
    email = config["email"]

    # Idempotent: remove previous demo data for this user
    existing = db.user.find_one({"email": email})
    if existing:
        db.expense.delete_many({"_id": {"$in": existing.get("expenses", [])}})
        db.budget.delete_many({"_id": {"$in": existing.get("budgets", [])}})
        db.user.delete_one({"email": email})
        print(f"  [{email}] previous data removed")

    user = User(
        _id=uuid.uuid4().hex,
        email=email,
        password=pbkdf2_sha256.hash(config["password"]),
    )

    expense_ids: list[str] = []
    budget_ids: list[str] = []

    for year in YEARS:
        for month in range(1, 13):
            date_str = f"{year}-{month:02d}-01"

            # Budget for this month
            budget = Budget(
                _id=uuid.uuid4().hex,
                amount=round(random.uniform(*config["budget_range"]), 2),
                date=date_str,
            )
            db.budget.insert_one(asdict(budget))
            budget_ids.append(budget._id)

            # Expenses for this month
            count = random.randint(*config["expense_count_range"])
            expenses = _make_expenses(date_str, count)
            db.expense.insert_many([asdict(e) for e in expenses])
            expense_ids.extend(e._id for e in expenses)

    user.expenses = expense_ids
    user.budgets = budget_ids
    db.user.insert_one(asdict(user))

    print(
        f"  [{email}]  budgets: {len(budget_ids)}  |  expenses: {len(expense_ids)}"
    )


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    print("HeadHouse — Demo Seed")
    print("=" * 44)

    app = create_app()
    with app.app_context():
        from flask import current_app
        db = current_app.db
        for config in DEMO_USERS:
            _seed_user(db, config)

    print("=" * 44)
    print("Done.  Log in with demo1@demo.com / demo1pass")
    print("       or  demo2@demo.com / demo2pass")


if __name__ == "__main__":
    main()
